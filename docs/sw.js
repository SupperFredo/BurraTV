// BurraTV v14.9 — Service Worker Network-First (toujours la dernière version, purge auto des anciens caches)
const CACHE = "burratv-pwa-v14-9-fix";

self.addEventListener("install", () => {
  self.skipWaiting();
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k)))
    ).then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET") return;

  const url = new URL(req.url);
  // Ne jamais intercepter les flux vidéo externes, proxies HLS ou APIs tierces
  if (url.origin !== self.location.origin) return;
  if (/\.(m3u8|m3u|ts|m4s|mp4|aac|key)(\?|$)/i.test(url.pathname)) return;

  // Stratégie Network-First : toujours récupérer la dernière version en ligne, cache uniquement hors ligne
  event.respondWith(
    fetch(req, { cache: "no-store" })
      .then((res) => {
        if (res && res.ok) {
          const clone = res.clone();
          caches.open(CACHE).then((cache) => cache.put(req, clone)).catch(() => {});
        }
        return res;
      })
      .catch(() => caches.match(req))
  );
});
