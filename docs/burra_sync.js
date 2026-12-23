// BurraTV v5.0 Shared Web & Tesla Engine (I18N FR/PT/ES + GitHub Sync + CRUD + Voice)
const BURRA_I18N = {
  fr: {
    flag: "🇫🇷", name: "Français", speech: "fr-FR",
    all: "🔥 Tout", es: "🇪🇸 ES", pt: "🇵🇹 PT", fr: "🇫🇷 FR", foot: "⚽ Foot EU", nhl: "🏒 NHL", fav: "★ Fav", custom: "➕ Perso", replay: "🎬 Replay",
    frOk: "🇫🇷 FR OK", withVpn: "🌍 + VPN", addCh: "➕ Chaîne", syncBtn: "☁️ Sync", voiceBtn: "🎙️",
    search: "Nom ou n° (1, Extremadura, RTP, Foot, NHL...)",
    ready: "BurraTV v5.0 — Prêt",
    theater: "⛶ Plein écran", showList: "☰ Chaînes",
    save: "Enregistrer", close: "Fermer", del: "Masquer / Suppr.", autoMeta: "✨ Auto Logo & Guide EPG",
    syncPull: "⬇️ Synchroniser", syncPush: "⬆️ Envoyer sur GitHub",
    editorAdd: "Ajouter une chaîne", editorEdit: "Modifier la chaîne",
    voiceListening: "🎙️ Parle maintenant (ex: 'TV Galicia', 'Chaîne 3', 'RTP 1')..."
  },
  pt: {
    flag: "🇵🇹", name: "Português", speech: "pt-PT",
    all: "🔥 Tudo", es: "🇪🇸 ES", pt: "🇵🇹 PT", fr: "🇫🇷 FR", foot: "⚽ Futebol", nhl: "🏒 NHL", fav: "★ Fav", custom: "➕ Meus", replay: "🎬 Replay",
    frOk: "🇫🇷 FR OK", withVpn: "🌍 + VPN", addCh: "➕ Canal", syncBtn: "☁️ Sync", voiceBtn: "🎙️",
    search: "Nome ou n.º (1, RTP, SIC, TVG, Futebol...)",
    ready: "BurraTV v5.0 — Pronto",
    theater: "⛶ Ecrã inteiro", showList: "☰ Canais",
    save: "Guardar", close: "Fechar", del: "Ocultar / Apagar", autoMeta: "✨ Auto Logótipo & Guia EPG",
    syncPull: "⬇️ Sincronizar", syncPush: "⬆️ Enviar para GitHub",
    editorAdd: "Adicionar canal", editorEdit: "Editar canal",
    voiceListening: "🎙️ Fala agora (ex: 'RTP 1', 'Canal 2', 'SIC')..."
  },
  es: {
    flag: "🇪🇸", name: "Español", speech: "es-ES",
    all: "🔥 Todo", es: "🇪🇸 ES", pt: "🇵🇹 PT", fr: "🇫🇷 FR", foot: "⚽ Fútbol", nhl: "🏒 NHL", fav: "★ Fav", custom: "➕ Míos", replay: "🎬 Replay",
    frOk: "🇫🇷 FR OK", withVpn: "🌍 + VPN", addCh: "➕ Canal", syncBtn: "☁️ Sync", voiceBtn: "🎙️",
    search: "Nombre o n.º (1, Extremadura, TVG, Sur...)",
    ready: "BurraTV v5.0 — Listo",
    theater: "⛶ Pantalla completa", showList: "☰ Canales",
    save: "Guardar", close: "Cerrar", del: "Ocultar / Borrar", autoMeta: "✨ Auto Logo y Guía EPG",
    syncPull: "⬇️ Sincronizar", syncPush: "⬆️ Subir a GitHub",
    editorAdd: "Añadir canal", editorEdit: "Editar canal",
    voiceListening: "🎙️ Habla ahora (ej: 'Extremadura', 'Canal 3')..."
  }
};

const BurraStore = {
  getLang() { return localStorage.getItem("burra_lang") || "fr"; },
  setLang(l) { localStorage.setItem("burra_lang", l); },
  t() { return BURRA_I18N[this.getLang()] || BURRA_I18N.fr; },

  getSyncCfg() {
    return {
      owner: localStorage.getItem("burra_gh_owner") || "SupperFredo",
      repo: localStorage.getItem("burra_gh_repo") || "BurraTV",
      branch: localStorage.getItem("burra_gh_branch") || "main",
      token: localStorage.getItem("burra_gh_token") || ""
    };
  },
  saveSyncCfg(cfg) {
    localStorage.setItem("burra_gh_owner", (cfg.owner || "SupperFredo").trim());
    localStorage.setItem("burra_gh_repo", (cfg.repo || "BurraTV").trim());
    localStorage.setItem("burra_gh_branch", (cfg.branch || "main").trim());
    localStorage.setItem("burra_gh_token", (cfg.token || "").trim());
  },

  getLocalSync() {
    try {
      const raw = localStorage.getItem("burra_user_sync");
      if (raw) return JSON.parse(raw);
    } catch (_) {}
    return { version: 1, updated_at: "", custom_channels: [], channel_overrides: {}, custom_order: [], favorites: ["extremadura_tv", "tv_galicia", "andalucia_tv"], hidden_ids: [] };
  },
  saveLocalSync(data) {
    data.updated_at = new Date().toISOString();
    localStorage.setItem("burra_user_sync", JSON.stringify(data));
  },

  async pullSyncFromGitHub() {
    const cfg = this.getSyncCfg();
    try {
      let jsonStr = null;
      if (cfg.token) {
        const res = await fetch(`https://api.github.com/repos/${cfg.owner}/${cfg.repo}/contents/docs/data/user_sync.json?ref=${cfg.branch}`, {
          headers: { Authorization: `Bearer ${cfg.token}`, Accept: "application/vnd.github+json" }
        });
        if (res.ok) {
          const obj = await res.json();
          jsonStr = decodeURIComponent(escape(atob((obj.content || "").replace(/\n/g, ""))));
        }
      }
      if (!jsonStr) {
        const res = await fetch(`https://raw.githubusercontent.com/${cfg.owner}/${cfg.repo}/${cfg.branch}/docs/data/user_sync.json?t=${Date.now()}`);
        if (res.ok) jsonStr = await res.text();
      }
      if (jsonStr) {
        const parsed = JSON.parse(jsonStr);
        this.saveLocalSync(parsed);
        return parsed;
      }
    } catch (e) { console.warn("Sync pull:", e); }
    return this.getLocalSync();
  },

  async pushSyncToGitHub(data) {
    this.saveLocalSync(data);
    const cfg = this.getSyncCfg();
    if (!cfg.token) return { ok: false, msg: "Sauvegardé en local (ajoute ton Token GitHub dans ☁️ Sync pour TV/Mobile/Tesla)" };
    try {
      const apiUrl = `https://api.github.com/repos/${cfg.owner}/${cfg.repo}/contents/docs/data/user_sync.json`;
      let sha = null;
      const g = await fetch(`${apiUrl}?ref=${cfg.branch}`, {
        headers: { Authorization: `Bearer ${cfg.token}`, Accept: "application/vnd.github+json" }
      });
      if (g.ok) sha = (await g.json()).sha;
      const contentB64 = btoa(unescape(encodeURIComponent(JSON.stringify(data, null, 2))));
      const body = { message: `sync: BurraTV Web/Tesla (${(data.custom_channels || []).length} custom)`, content: contentB64, branch: cfg.branch };
      if (sha) body.sha = sha;
      const p = await fetch(apiUrl, {
        method: "PUT",
        headers: { Authorization: `Bearer ${cfg.token}`, Accept: "application/vnd.github+json", "Content-Type": "application/json" },
        body: JSON.stringify(body)
      });
      if (!p.ok) return { ok: false, msg: `Erreur GitHub HTTP ${p.status}` };
      return { ok: true, msg: `☁️ Synchronisé sur ${cfg.owner}/${cfg.repo} !` };
    } catch (e) {
      return { ok: false, msg: String(e) };
    }
  },

  mergeCatalog(baseCatalog, syncData) {
    const hidden = new Set(syncData.hidden_ids || []);
    const overrides = syncData.channel_overrides || {};
    const customList = syncData.custom_channels || [];

    const base = (baseCatalog.channels || []).filter(c => !hidden.has(c.id)).map(c => {
      const ov = overrides[c.id];
      if (!ov) return c;
      return {
        ...c,
        name: ov.name || c.name,
        country: ov.country || c.country,
        region: ov.region || c.region,
        logo: ov.logo !== undefined ? ov.logo : c.logo,
        epg_id: ov.epg_id !== undefined ? ov.epg_id : c.epg_id,
        web_player: ov.web_player !== undefined ? ov.web_player : c.web_player,
        replay_url: ov.replay_url !== undefined ? ov.replay_url : c.replay_url,
        required_vpn: ov.required_vpn !== undefined ? ov.required_vpn : c.required_vpn,
        works_in_france: ov.works_in_france !== undefined ? ov.works_in_france : c.works_in_france,
        streams: (ov.streams && ov.streams.length) ? ov.streams : c.streams
      };
    });
    const baseIds = new Set(base.map(c => c.id));
    const extras = customList.filter(c => !baseIds.has(c.id) && !hidden.has(c.id));
    let combined = [...extras, ...base];

    const order = syncData.custom_order || [];
    if (order.length) {
      const map = new Map(combined.map(c => [c.id, c]));
      const ordered = [];
      const seen = new Set();
      order.forEach(id => { if (map.has(id) && !seen.has(id)) { ordered.push(map.get(id)); seen.add(id); } });
      combined.forEach(c => { if (!seen.has(c.id)) ordered.push(c); });
      combined = ordered;
    }
    return combined.map((c, idx) => ({ ...c, _num: idx + 1 }));
  },

  autoSuggestMeta(name, country, url, channels) {
    const norm = (s) => (s || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().trim();
    const nq = norm(name);
    let logo = "", epg = "";
    if (nq) {
      const m = channels.find(c => norm(c.name) === nq) || channels.find(c => norm(c.name).includes(nq));
      if (m) { logo = m.logo || ""; epg = m.epg_id || ""; }
    }
    if (!logo && url && url.startsWith("http")) {
      try { logo = `https://www.google.com/s2/favicons?sz=128&domain=${new URL(url).hostname}`; } catch (_) {}
    }
    if (!epg && nq) {
      const pascal = name.split(/[^A-Za-z0-9]+/).filter(Boolean).map(w => w[0].toUpperCase() + w.slice(1)).join("");
      const tld = ({ PT: "pt", FR: "fr", UK: "uk", CH: "ch", BE: "be" }[country] || "es");
      epg = `${pascal}.${tld}`;
    }
    return { logo, epg };
  },

  startVoice(onCommand, onToast) {
    const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SR) { onToast("Reconnaissance vocale non supportée sur ce navigateur"); return; }
    const rec = new SR();
    rec.lang = this.t().speech;
    rec.interimResults = false;
    rec.maxAlternatives = 1;
    onToast(this.t().voiceListening);
    rec.onresult = (ev) => {
      const spoken = ev.results[0][0].transcript || "";
      onCommand(spoken);
    };
    rec.onerror = () => onToast("Micro non autorisé ou indisponible");
    rec.start();
  }
};
