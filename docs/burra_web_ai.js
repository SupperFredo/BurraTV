// BurraTV v16.7 — Module partagé Web/iOS/Tesla : Cache Network-First, Proxy HLS & Traduction IA en direct
window.BurraWebEngine = (function () {
  const GEMINI_MODELS = [
    "gemini-2.5-flash-lite",
    "gemini-2.5-flash",
    "gemini-2.0-flash-lite",
    "gemini-2.0-flash"
  ];

  // --- 1. Service Worker Network-First + purge auto des anciens caches ---
  function registerFreshSw() {
    if (!("serviceWorker" in navigator)) return;
    let reloaded = false;
    navigator.serviceWorker.addEventListener("controllerchange", () => {
      if (reloaded) return;
      reloaded = true;
      window.location.reload();
    });
    navigator.serviceWorker.register("./sw.js", { updateViaCache: "none" })
      .then((reg) => {
        try { reg.update(); } catch (_) {}
      })
      .catch(() => {});
  }

  // --- 2. Proxy HLS Cloudflare Worker ---
  function getProxyUrl() {
    return (localStorage.getItem("burra_hls_proxy") || "").trim().replace(/\/+$/, "");
  }
  function setProxyUrl(url) {
    localStorage.setItem("burra_hls_proxy", (url || "").trim().replace(/\/+$/, ""));
  }
  function wrapProxy(streamUrl) {
    const base = getProxyUrl();
    if (!base || !streamUrl || !streamUrl.startsWith("http")) return streamUrl;
    if (streamUrl.startsWith(base)) return streamUrl;
    const sep = base.includes("?") ? "&" : "?";
    return `${base}${sep}url=${encodeURIComponent(streamUrl)}`;
  }

  // --- 3. Encodeur WAV 16 kHz Mono PCM 16-bit (léger & compatible Gemini Audio) ---
  function downsampleAndEncodeWav16k(floatChunks, inputSampleRate) {
    let totalLen = 0;
    for (const c of floatChunks) totalLen += c.length;
    if (totalLen === 0) return { base64: "", rms: 0 };

    const merged = new Float32Array(totalLen);
    let offset = 0;
    for (const c of floatChunks) {
      merged.set(c, offset);
      offset += c.length;
    }

    // Calcul RMS pour détecter le silence ou le blocage CORS (tampon 100 % nul)
    let sumSq = 0;
    for (let i = 0; i < merged.length; i++) sumSq += merged[i] * merged[i];
    const rms = Math.sqrt(sumSq / merged.length);
    if (rms < 0.0025) return { base64: "", rms };

    const targetRate = 16000;
    const ratio = inputSampleRate / targetRate;
    const outLen = Math.max(1, Math.floor(merged.length / ratio));
    const buf = new ArrayBuffer(44 + outLen * 2);
    const view = new DataView(buf);

    const writeStr = (pos, s) => { for (let i = 0; i < s.length; i++) view.setUint8(pos + i, s.charCodeAt(i)); };
    writeStr(0, "RIFF");
    view.setUint32(4, 36 + outLen * 2, true);
    writeStr(8, "WAVE");
    writeStr(12, "fmt ");
    view.setUint32(16, 16, true);
    view.setUint16(20, 1, true);
    view.setUint16(22, 1, true);
    view.setUint32(24, targetRate, true);
    view.setUint32(28, targetRate * 2, true);
    view.setUint16(32, 2, true);
    view.setUint16(34, 16, true);
    writeStr(36, "data");
    view.setUint32(40, outLen * 2, true);

    let w = 44;
    for (let i = 0; i < outLen; i++) {
      const s = Math.max(-1, Math.min(1, merged[Math.floor(i * ratio)] || 0));
      view.setInt16(w, s < 0 ? s * 0x8000 : s * 0x7FFF, true);
      w += 2;
    }

    const bytes = new Uint8Array(buf);
    let bin = "";
    const step = 0x8000;
    for (let i = 0; i < bytes.length; i += step) {
      bin += String.fromCharCode.apply(null, bytes.subarray(i, i + step));
    }
    return { base64: btoa(bin), rms };
  }

  // --- 4. Moteur de Traduction IA Web en direct (Audio Gemini + CC natif + Voix Web Speech gratuite) ---
  class WebAiTranslator {
    constructor(videoEl, onSubtitle, onStatus) {
      this.videoEl = videoEl;
      this.onSubtitle = onSubtitle || (() => {});
      this.onStatus = onStatus || (() => {});
      this.active = false;
      this.audioCtx = null;
      this.sourceNode = null;
      this.processorNode = null;
      this.chunks = [];
      this.timer = null;
      this.clearSubTimer = null;
      this.inFlight = false;
      this.apiCalls = 0;
      this.modelIdx = 0;
      this.keyCooldowns = {};
      this.keyCursor = 0;
      this.zeroRmsStreak = 0;
      this.lastSpoken = "";
      this.attachedTracks = new WeakSet();
    }

    getConfig() {
      return {
        apiKey: (localStorage.getItem("burra_gemini_key") || "").trim(),
        targetLang: localStorage.getItem("burra_ai_lang") || "fr",
        voiceEnabled: localStorage.getItem("burra_ai_voice") === "1",
        chunkSec: parseInt(localStorage.getItem("burra_ai_chunk_sec") || "5", 10) || 5
      };
    }

    saveConfig(cfg) {
      if (cfg.apiKey !== undefined) localStorage.setItem("burra_gemini_key", cfg.apiKey.trim());
      if (cfg.targetLang !== undefined) localStorage.setItem("burra_ai_lang", cfg.targetLang);
      if (cfg.voiceEnabled !== undefined) localStorage.setItem("burra_ai_voice", cfg.voiceEnabled ? "1" : "0");
      if (cfg.chunkSec !== undefined) localStorage.setItem("burra_ai_chunk_sec", String(cfg.chunkSec));
    }

    langLabel(code) {
      return ({ fr: "French", pt: "European Portuguese", es: "Spanish", en: "English" })[code] || "French";
    }

    speechLocale(code) {
      return ({ fr: "fr-FR", pt: "pt-PT", es: "es-ES", en: "en-US" })[code] || "fr-FR";
    }

    emitStatus(text) {
      this.onStatus({ active: this.active, text, apiCalls: this.apiCalls, model: GEMINI_MODELS[this.modelIdx] });
    }

    showLine(line) {
      const clean = (line || "").replace(/\s+/g, " ").trim();
      if (!clean || clean === "-" || clean === "..." || /^\[?(silence|musique|music|applause|none)\]?$/i.test(clean)) return;
      this.onSubtitle(clean);
      clearTimeout(this.clearSubTimer);
      this.clearSubTimer = setTimeout(() => this.onSubtitle(""), 8500);

      const cfg = this.getConfig();
      if (cfg.voiceEnabled && "speechSynthesis" in window && clean !== this.lastSpoken) {
        this.lastSpoken = clean;
        try {
          const prevVol = this.videoEl.volume;
          this.videoEl.volume = Math.min(prevVol, 0.25);
          const utt = new SpeechSynthesisUtterance(clean);
          utt.lang = this.speechLocale(cfg.targetLang);
          utt.rate = 1.08;
          utt.onend = () => { this.videoEl.volume = prevVol || 1.0; };
          utt.onerror = () => { this.videoEl.volume = prevVol || 1.0; };
          window.speechSynthesis.cancel();
          window.speechSynthesis.speak(utt);
        } catch (_) {}
      }
    }

    bindTextTracks() {
      try {
        const tracks = this.videoEl.textTracks;
        if (!tracks) return;
        for (let i = 0; i < tracks.length; i++) {
          const tr = tracks[i];
          if (this.attachedTracks.has(tr)) continue;
          this.attachedTracks.add(tr);
          tr.addEventListener("cuechange", () => {
            if (!this.active || !tr.activeCues || !tr.activeCues.length) return;
            const rawText = Array.from(tr.activeCues).map(c => c.text || "").join(" ").trim();
            if (rawText) this.translateTextCue(rawText);
          });
        }
      } catch (_) {}
    }

    start() {
      const cfg = this.getConfig();
      if (!cfg.apiKey) {
        this.emitStatus("Ajoute ta clé API Gemini gratuite pour activer Trad IA");
        return false;
      }
      this.stop(false);
      this.active = true;
      this.zeroRmsStreak = 0;
      this.chunks = [];
      this.bindTextTracks();

      try {
        const AudioCtx = window.AudioContext || window.webkitAudioContext;
        if (!this.audioCtx) {
          this.audioCtx = new AudioCtx();
        }
        if (this.audioCtx.state === "suspended") {
          this.audioCtx.resume().catch(() => {});
        }
        if (!this.sourceNode) {
          this.sourceNode = this.audioCtx.createMediaElementSource(this.videoEl);
          this.sourceNode.connect(this.audioCtx.destination);
        }
        this.processorNode = this.audioCtx.createScriptProcessor(4096, 1, 1);
        this.processorNode.onaudioprocess = (ev) => {
          if (!this.active || this.videoEl.paused || this.videoEl.ended) return;
          const ch0 = ev.inputBuffer.getChannelData(0);
          this.chunks.push(new Float32Array(ch0));
        };
        this.sourceNode.connect(this.processorNode);
        this.processorNode.connect(this.audioCtx.destination);
      } catch (err) {
        this.emitStatus("Capture audio bloquée par le navigateur — utilise le Proxy HLS dans Réglages");
        return false;
      }

      const intervalMs = Math.max(3500, cfg.chunkSec * 1000);
      this.timer = setInterval(() => this.flushAudioChunk(), intervalMs);
      this.emitStatus(cfg.voiceEnabled ? `Trad IA active (Sous-titres + Voix · ${cfg.chunkSec}s)` : `Trad IA active (Éco Sous-titres · ${cfg.chunkSec}s)`);
      return true;
    }

    stop(clearSub = true) {
      this.active = false;
      if (this.timer) { clearInterval(this.timer); this.timer = null; }
      if (this.processorNode) {
        try { this.processorNode.disconnect(); } catch (_) {}
        this.processorNode = null;
      }
      this.chunks = [];
      if ("speechSynthesis" in window) {
        try { window.speechSynthesis.cancel(); } catch (_) {}
      }
      if (clearSub) this.onSubtitle("");
      this.emitStatus("Trad IA désactivée");
    }

    getAllApiKeys() {
      const raw = this.getConfig().apiKey || "";
      const seen = new Set();
      return raw.split(/[\r\n,; ]+/)
        .map((k) => k.trim())
        .filter((k) => k.length >= 16 && !seen.has(k) && seen.add(k));
    }

    pickActiveApiKey(excludeSet) {
      const keys = this.getAllApiKeys().filter((k) => !excludeSet || !excludeSet.has(k));
      if (!keys.length) return null;
      const now = Date.now();
      const ready = keys.filter((k) => (this.keyCooldowns[k] || 0) <= now);
      if (ready.length) {
        const picked = ready[this.keyCursor % ready.length];
        this.keyCursor = (this.keyCursor + 1) % ready.length;
        return picked;
      }
      keys.sort((a, b) => (this.keyCooldowns[a] || 0) - (this.keyCooldowns[b] || 0));
      return keys[0];
    }

    markApiKeyRateLimited(key, cooldownSec = 62) {
      if (key) this.keyCooldowns[key] = Date.now() + cooldownSec * 1000;
    }

    async callGemini(parts) {
      const allKeys = this.getAllApiKeys();
      if (!allKeys.length) return null;
      const triedKeys = new Set();

      while (triedKeys.size < allKeys.length) {
        const activeKey = this.pickActiveApiKey(triedKeys);
        if (!activeKey) break;
        triedKeys.add(activeKey);

        for (let attempt = 0; attempt < GEMINI_MODELS.length; attempt++) {
          const idx = (this.modelIdx + attempt) % GEMINI_MODELS.length;
          const model = GEMINI_MODELS[idx];
          const url = `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent?key=${encodeURIComponent(activeKey)}`;
          try {
            this.apiCalls++;
            const res = await fetch(url, {
              method: "POST",
              headers: { "Content-Type": "application/json" },
              body: JSON.stringify({
                contents: [{ parts }],
                generationConfig: { temperature: 0.1, maxOutputTokens: 90 }
              })
            });
            if (res.status === 429) {
              this.markApiKeyRateLimited(activeKey, 62);
              this.modelIdx = (idx + 1) % GEMINI_MODELS.length;
              if (allKeys.length > 1) break;
              continue;
            }
            if (res.status === 503 || res.status === 404) {
              this.modelIdx = (idx + 1) % GEMINI_MODELS.length;
              continue;
            }
            if (!res.ok) {
              this.emitStatus(`Erreur Gemini HTTP ${res.status} (vérifie ta clé API)`);
              return null;
            }
            const data = await res.json();
            this.modelIdx = idx;
            const text = data?.candidates?.[0]?.content?.parts?.[0]?.text || "";
            return text.trim();
          } catch (_) {
            this.modelIdx = (idx + 1) % GEMINI_MODELS.length;
          }
        }
      }
      this.emitStatus("Quota Gemini saturé (429) — pause automatique 62s");
      return null;
    }

    async translateTextCue(rawCue) {
      if (this.inFlight || !this.active) return;
      this.inFlight = true;
      try {
        const cfg = this.getConfig();
        const prompt = `Translate this live TV subtitle naturally into ${this.langLabel(cfg.targetLang)}. Return ONLY the translated line, max 18 words:\n${rawCue}`;
        const out = await this.callGemini([{ text: prompt }]);
        if (out && this.active) {
          this.showLine(out);
          this.emitStatus(`Trad CC active (${this.apiCalls} req · ${GEMINI_MODELS[this.modelIdx]})`);
        }
      } finally {
        this.inFlight = false;
      }
    }

    async flushAudioChunk() {
      if (!this.active || this.inFlight || this.videoEl.paused || this.videoEl.ended) {
        this.chunks = [];
        return;
      }
      const batch = this.chunks;
      this.chunks = [];
      if (!batch.length) return;

      const sr = this.audioCtx ? this.audioCtx.sampleRate : 48000;
      const { base64, rms } = downsampleAndEncodeWav16k(batch, sr);

      if (!base64) {
        if (!this.videoEl.muted && this.videoEl.readyState >= 3 && rms === 0) {
          this.zeroRmsStreak++;
          if (this.zeroRmsStreak >= 2) {
            const hasProxy = !!getProxyUrl();
            this.emitStatus(
              hasProxy
                ? "Audio muet — relance la chaîne avec le Proxy HLS pour l'écoute IA"
                : "Audio protégé CORS — ajoute ton Proxy HLS Cloudflare dans Réglages"
            );
          }
        }
        return;
      }

      this.zeroRmsStreak = 0;
      this.inFlight = true;
      try {
        const cfg = this.getConfig();
        const prompt = `Listen to this live TV audio excerpt and translate spoken words naturally into ${this.langLabel(cfg.targetLang)}. If only music, crowd noise, or silence, reply with a single hyphen "-". Return ONLY the short translated subtitle line (no quotes, no explanations).`;
        const out = await this.callGemini([
          { text: prompt },
          { inline_data: { mime_type: "audio/wav", data: base64 } }
        ]);
        if (out && this.active) {
          this.showLine(out);
          this.emitStatus(
            `${cfg.voiceEnabled ? "Sous-titres + Voix" : "Éco Sous-titres"} · ${this.apiCalls} req (${GEMINI_MODELS[this.modelIdx]})`
          );
        }
      } finally {
        this.inFlight = false;
      }
    }
  }

  return {
    registerFreshSw,
    getProxyUrl,
    setProxyUrl,
    wrapProxy,
    WebAiTranslator
  };
})();
