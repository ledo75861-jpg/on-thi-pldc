// Service worker: giữ bản sao trang để mở được khi mạng chập chờn. Luôn lấy mạng trước để thấy bản mới.
/* global __PHIEN_BAN__ */
const CACHE_TRANG = 'pldc-trang-' + __PHIEN_BAN__;

self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', (e) => {
  e.waitUntil(
    (async () => {
      for (const k of await caches.keys()) if (k !== CACHE_TRANG) await caches.delete(k);
      await self.clients.claim();
    })(),
  );
});

self.addEventListener('fetch', (e) => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET' || url.origin !== self.location.origin) return;
  e.respondWith(
    (async () => {
      const c = await caches.open(CACHE_TRANG);
      try {
        const r = await fetch(e.request);
        if (r.ok) c.put(e.request, r.clone());
        return r;
      } catch (err) {
        const co = await c.match(e.request, { ignoreSearch: true });
        if (co) return co;
        throw err;
      }
    })(),
  );
});
