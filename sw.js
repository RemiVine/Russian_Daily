// Russian Daily: cache only the local application shell, never third-party audio.
// Change VERSION if the offline shell or icons are changed in a future release.
const VERSION = 'shrimp-v1-20261210';
const ROOT = new URL(self.registration.scope);
const PREFIX = 'russian-daily-pwa:' + ROOT.href + ':';
const CACHE = PREFIX + VERSION;
const local = path => new URL(path, ROOT).href;
const HOME = local('index.html');
const ASSETS = ['index.html','manifest.webmanifest','icon-192.png','icon-512.png','icon-maskable-512.png'].map(local);
const STATIC = new Set(ASSETS.filter(url => url !== HOME));
self.addEventListener('install', event => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE);
    await cache.addAll(ASSETS.map(url => new Request(url, {cache:'reload'})));
  })());
  // An existing app can finish its session before a new worker takes over.
});
self.addEventListener('activate', event => {
  event.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys.filter(key => key.startsWith(PREFIX) && key !== CACHE).map(key => caches.delete(key)));
    await self.clients.claim();
  })());
});
async function navigation(request) {
  const cache = await caches.open(CACHE);
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), 5000);
  try {
    const response = await fetch(request, {cache:'no-cache', signal:controller.signal});
    if (response.ok && !response.redirected && (response.headers.get('content-type') || '').includes('text/html')) {
      // A single canonical key also works for dated email URLs (?day=...).
      try { await cache.put(HOME, response.clone()); } catch (_) { /* still serve online */ }
      return response;
    }
    return (await cache.match(HOME)) || response;
  } catch (_) {
    return (await cache.match(HOME)) || new Response('Connect to the internet once to load Russian Daily.', {status:503,headers:{'Content-Type':'text/plain; charset=utf-8'}});
  } finally { clearTimeout(timer); }
}
self.addEventListener('fetch', event => {
  const request = event.request;
  if (request.method !== 'GET') return;
  const url = new URL(request.url);
  if (url.origin !== ROOT.origin) return;
  if (request.mode === 'navigate' && (url.pathname === ROOT.pathname || url.pathname === new URL(HOME).pathname)) {
    event.respondWith(navigation(request));
    return;
  }
  if (STATIC.has(url.href)) {
    event.respondWith((async () => {
      const cache = await caches.open(CACHE);
      return (await cache.match(request)) || fetch(request);
    })());
  }
  // Everything else (external players, pronunciation requests, other sites) is untouched.
});
