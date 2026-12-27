/**
 * BurraTV v14.6 — Proxy HLS Cloudflare Worker (Gratuit : 100 000 req/jour)
 * Débloque les flux CORS & HTTP sur iPhone, iPad, Chrome, Edge et Tesla,
 * et active la capture audio Web Audio API pour la Traduction IA en direct !
 *
 * Déploiement en 2 minutes :
 * 1. Ouvre https://dash.cloudflare.com -> Workers & Pages -> Create -> Create Worker
 * 2. Donne un nom (ex: burratv-proxy) -> Deploy -> Edit code
 * 3. Remplace tout le contenu par ce script -> Deploy
 * 4. Copie l'URL (ex: https://burratv-proxy.<ton-compte>.workers.dev)
 * 5. Colle cette URL dans BurraTV Web / iPhone / Tesla -> Réglages -> URL Proxy HLS
 */

// Optionnel : définis une clé secrète si tu veux verrouiller ton proxy (sinon laisse vide "")
const OPTIONAL_SECRET_TOKEN = "";

const CORS_HEADERS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Methods": "GET, HEAD, OPTIONS",
  "Access-Control-Allow-Headers": "*",
  "Access-Control-Expose-Headers": "*",
};

function smartRefererFor(targetUrl) {
  const low = targetUrl.toLowerCase();
  if (low.includes("rtp.pt") || low.includes("rtp-pull")) return "https://www.rtp.pt/";
  if (low.includes("iol.pt") || low.includes("tvi")) return "https://tviplayer.iol.pt/";
  if (low.includes("telemadrid")) return "https://www.telemadrid.es/";
  if (low.includes("cartv") || low.includes("aragon")) return "https://www.cartv.es/";
  if (low.includes("rtve") || low.includes("akamaized")) return "https://www.rtve.es/";
  try {
    return new URL(targetUrl).origin + "/";
  } catch (_) {
    return "";
  }
}

function buildProxyLink(workerOrigin, absoluteTargetUrl, refOverride, tokenParam) {
  let out = `${workerOrigin}/?url=${encodeURIComponent(absoluteTargetUrl)}`;
  if (refOverride) out += `&ref=${encodeURIComponent(refOverride)}`;
  if (tokenParam) out += `&token=${encodeURIComponent(tokenParam)}`;
  return out;
}

function rewriteM3u8Playlist(playlistText, finalUpstreamUrl, workerOrigin, refOverride, tokenParam) {
  const resolveAbs = (raw) => {
    try {
      return new URL(raw.trim(), finalUpstreamUrl).toString();
    } catch (_) {
      return raw.trim();
    }
  };

  return playlistText
    .split(/\r?\n/)
    .map((line) => {
      const trimmed = line.trim();
      if (!trimmed) return line;

      // Réécrire les attributs URI="..." (clés AES, pistes audio/sous-titres, segments d'init)
      if (trimmed.startsWith("#")) {
        if (trimmed.includes('URI="')) {
          return line.replace(/URI="([^"]+)"/g, (_, uriVal) => {
            const abs = resolveAbs(uriVal);
            return `URI="${buildProxyLink(workerOrigin, abs, refOverride, tokenParam)}"`;
          });
        }
        return line;
      }

      // Ligne d'URL de segment (.ts, .m4s) ou sous-playlist (.m3u8)
      const absUrl = resolveAbs(trimmed);
      return buildProxyLink(workerOrigin, absUrl, refOverride, tokenParam);
    })
    .join("\n");
}

export default {
  async fetch(request) {
    if (request.method === "OPTIONS") {
      return new Response(null, { status: 204, headers: CORS_HEADERS });
    }

    const reqUrl = new URL(request.url);
    const target = reqUrl.searchParams.get("url");
    const refOverride = reqUrl.searchParams.get("ref") || "";
    const tokenParam = reqUrl.searchParams.get("token") || "";

    if (OPTIONAL_SECRET_TOKEN && tokenParam !== OPTIONAL_SECRET_TOKEN) {
      return new Response("Forbidden (invalid token)", { status: 403, headers: CORS_HEADERS });
    }

    if (!target || (!target.startsWith("http://") && !target.startsWith("https://"))) {
      return new Response(
        JSON.stringify({
          app: "BurraTV HLS Proxy Worker",
          status: "online",
          usage: `${reqUrl.origin}/?url=https://exemple.com/flux.m3u8`,
        }),
        { status: 200, headers: { ...CORS_HEADERS, "Content-Type": "application/json; charset=utf-8" } }
      );
    }

    const referer = refOverride || smartRefererFor(target);
    const upstreamHeaders = new Headers({
      "User-Agent":
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
      "Accept": "*/*",
      "Accept-Language": "fr-FR,fr;q=0.9,en;q=0.8",
    });
    if (referer) {
      upstreamHeaders.set("Referer", referer);
      try {
        upstreamHeaders.set("Origin", new URL(referer).origin);
      } catch (_) {}
    }
    const rangeHeader = request.headers.get("Range");
    if (rangeHeader) upstreamHeaders.set("Range", rangeHeader);

    let upstream;
    try {
      upstream = await fetch(target, {
        method: request.method === "HEAD" ? "HEAD" : "GET",
        headers: upstreamHeaders,
        redirect: "follow",
      });
    } catch (err) {
      return new Response(`Upstream error: ${err && err.message ? err.message : "network"}`, {
        status: 502,
        headers: CORS_HEADERS,
      });
    }

    const finalUrl = upstream.url || target;
    const ctype = (upstream.headers.get("content-type") || "").toLowerCase();
    const isPlaylist =
      ctype.includes("mpegurl") ||
      ctype.includes("m3u") ||
      finalUrl.toLowerCase().includes(".m3u8") ||
      target.toLowerCase().includes(".m3u8");

    if (isPlaylist && request.method !== "HEAD" && upstream.ok) {
      const text = await upstream.text();
      if (text.trimStart().startsWith("#EXTM3U")) {
        const rewritten = rewriteM3u8Playlist(text, finalUrl, reqUrl.origin, refOverride, tokenParam);
        return new Response(rewritten, {
          status: upstream.status,
          headers: {
            ...CORS_HEADERS,
            "Content-Type": "application/vnd.apple.mpegurl; charset=utf-8",
            "Cache-Control": "no-store",
          },
        });
      }
      return new Response(text, {
        status: upstream.status,
        headers: { ...CORS_HEADERS, "Content-Type": ctype || "text/plain; charset=utf-8" },
      });
    }

    // Relais binaire direct en streaming (segments .ts, .m4s, .mp4, .aac, clés AES)
    const outHeaders = new Headers(CORS_HEADERS);
    for (const h of ["content-type", "content-length", "content-range", "accept-ranges"]) {
      const v = upstream.headers.get(h);
      if (v) outHeaders.set(h, v);
    }
    outHeaders.set("Cache-Control", "no-store");

    return new Response(upstream.body, {
      status: upstream.status,
      headers: outHeaders,
    });
  },
};
