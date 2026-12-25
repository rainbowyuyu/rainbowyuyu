/* Rainbow Portfolio Service Worker — Cache-First for immutable assets, SWR for HTML & daily metrics. */
const CACHE_NAME = 'rainbow-atelier-cf-v7';
const IMMUTABLE_RE = /\/assets\/.*\.(?:webp|png|jpg|jpeg|svg|css|js)(?:\?.*)?$/i;
const SWR_RE = /(?:\/$|\/index\.html|\/styles\.css|\/script\.js|\/github-metrics\/|\/profile-3d-contrib\/|\/profile-snake-contrib\/)/i;

self.addEventListener('install', (event) => {
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k)))
    ).then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET' || req.headers.has('range')) return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  if (url.pathname.endsWith('.mp4')) return;

  if (IMMUTABLE_RE.test(url.pathname + url.search)) {
    event.respondWith(
      caches.open(CACHE_NAME).then((cache) =>
        cache.match(req).then((hit) => {
          if (hit) return hit;
          return fetch(req).then((res) => {
            if (res && res.ok) cache.put(req, res.clone());
            return res;
          });
        })
      )
    );
    return;
  }

  if (SWR_RE.test(url.pathname)) {
    event.respondWith(
      caches.open(CACHE_NAME).then((cache) =>
        cache.match(req).then((hit) => {
          const networkFetch = fetch(req).then((res) => {
            if (res && res.ok) cache.put(req, res.clone());
            return res;
          }).catch(() => hit);
          return hit || networkFetch;
        })
      )
    );
  }
});
