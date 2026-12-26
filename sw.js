const CACHE = 'sakoon-v32';
const ASSETS = [
  './',
  './index.html',
  './quran-text.js',
  './manifest.webmanifest',
  './icon.svg',
  './icon-192.png',
  './icon-512.png',
  './apple-touch-icon.png',
  './vendor/pdf.min.js',
  './vendor/pdf.worker.min.js'
];

self.addEventListener('install', (event) => {
  event.waitUntil(caches.open(CACHE).then((cache) => cache.addAll(ASSETS)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k)))).then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  if (event.request.method !== 'GET') return;
  const isPage = event.request.mode === 'navigate';
  event.respondWith(
    fetch(event.request).then((res) => {
      if (res && res.status === 200 && (res.type === 'basic' || event.request.url.startsWith(self.location.origin))) {
        const copy = res.clone();
        caches.open(CACHE).then((cache) => cache.put(event.request, copy));
      }
      return res;
    }).catch(async () => {
      const cached = await caches.match(event.request);
      if (cached) return cached;
      if (isPage) return caches.match('./index.html');
      return Response.error();
    })
  );
});
