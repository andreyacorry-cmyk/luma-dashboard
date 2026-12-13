// Luma offline cache. Bump V when you change files so phones pick up the new version.
const V = 'luma-v7';
const SHELL = [
  './', 'index.html', 'config.js', 'manifest.webmanifest',
  'icons/icon-192.png', 'icons/icon-512.png', 'icons/apple-touch-icon.png',
  'https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/dist/umd/supabase.js'
];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(V).then(c => Promise.all(SHELL.map(u => c.add(u).catch(() => {})))));
  self.skipWaiting();
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(ks => Promise.all(ks.filter(k => k !== V).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const r = e.request;
  if (r.method !== 'GET') return;
  const u = new URL(r.url);
  if (/\/(rest|auth|realtime)\/v1\//.test(u.pathname)) return; // live data, never cached
  if (u.origin === location.origin && u.pathname.endsWith('/config.js')) {
    e.respondWith(fetch(r).then(res => {
      if (res.ok) { const c = res.clone(); caches.open(V).then(x => x.put('config.js', c)); }
      return res;
    }).catch(() => caches.match('config.js')));
    return;
  }
  if (r.mode === 'navigate') {
    // newest page when online, cached page when offline
    e.respondWith(fetch(r).then(res => {
      // only the app's own page is kept for offline use, never another page under this address
      const root = new URL('./', self.registration.scope).pathname;
      if (res.ok && (u.pathname === root || u.pathname === root + 'index.html')) { const c = res.clone(); caches.open(V).then(x => x.put('index.html', c)); }
      return res;
    }).catch(() => caches.match('index.html')));
    return;
  }
  e.respondWith(caches.match(r).then(hit => {
    const net = fetch(r).then(res => {
      if (res.ok || res.type === 'opaque') { const c = res.clone(); caches.open(V).then(x => x.put(r, c)); }
      return res;
    }).catch(() => hit);
    return hit || net;
  }));
});
