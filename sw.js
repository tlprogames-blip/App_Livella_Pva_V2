// Camper in Piano: service worker. Tiene l'app in memoria così si apre anche senza rete.
// Per forzare l'aggiornamento di tutti i file, cambia il numero di versione qui sotto.
const CACHE = 'camper-in-piano-v1.3.3';
// Quello che serve per aprire l'app senza rete. Ogni file è indipendente: se uno manca non blocca gli altri,
// e quello che manca si salva alla prima volta che viene richiesto.
const FILES = ['./', './index.html', './manifest.webmanifest'];

self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE)
      .then(c => Promise.all(FILES.map(f => c.add(f).catch(() => null))))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

// Risponde subito dalla memoria e intanto scarica la versione nuova per la volta dopo.
self.addEventListener('fetch', event => {
  const req = event.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== self.location.origin) return;
  event.respondWith((async () => {
    const cache = await caches.open(CACHE);
    const hit = await cache.match(req, { ignoreSearch: true });
    const refresh = fetch(req).then(res => { if (res && res.ok) cache.put(req, res.clone()); return res; }).catch(() => null);
    if (hit) { event.waitUntil(refresh); return hit; }
    return (await refresh) || (await cache.match('./index.html')) || new Response('Offline', { status: 503 });
  })());
});
