// Service worker: aplikacia funguje aj bez internetu. Generuje tools/build_sw.py, needitovat rucne.
const CACHE = 'fakturacia-ee2893ccfb';
const SHELL = ["./", "icons/icon-192.png", "icons/icon-512.png", "icons/maskable-512.png", "manifest.webmanifest", "vendor/app.css", "vendor/chart.umd.js", "vendor/fa/css/all.min.css", "vendor/fa/webfonts/fa-brands-400.woff2", "vendor/fa/webfonts/fa-regular-400.woff2", "vendor/fa/webfonts/fa-solid-900.woff2", "vendor/fa/webfonts/fa-v4compatibility.woff2", "vendor/fonts/inter-latin-300-normal.woff2", "vendor/fonts/inter-latin-400-normal.woff2", "vendor/fonts/inter-latin-500-normal.woff2", "vendor/fonts/inter-latin-600-normal.woff2", "vendor/fonts/inter-latin-700-normal.woff2", "vendor/fonts/inter-latin-800-normal.woff2", "vendor/fonts/inter-latin-ext-300-normal.woff2", "vendor/fonts/inter-latin-ext-400-normal.woff2", "vendor/fonts/inter-latin-ext-500-normal.woff2", "vendor/fonts/inter-latin-ext-600-normal.woff2", "vendor/fonts/inter-latin-ext-700-normal.woff2", "vendor/fonts/inter-latin-ext-800-normal.woff2", "vendor/html2canvas.min.js", "vendor/inter.css", "vendor/jspdf.umd.min.js", "vendor/jszip.min.js"];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return; // Google Drive a prihlasenie idu vzdy priamo na internet
  const home = new URL('./', location).pathname;
  if (url.pathname.startsWith(home + 'preview/')) return; // skusobna verzia sa necachuje
  if (req.mode === 'navigate' || url.pathname.endsWith('/') || url.pathname.endsWith('index.html')) {
    e.respondWith(fetch(req).then(res => { const copy = res.clone(); caches.open(CACHE).then(c => c.put('./', copy)); return res; })
      .catch(() => caches.match('./')));
    return;
  }
  e.respondWith(caches.match(req).then(hit => hit || fetch(req).then(res => {
    if (res.ok) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); }
    return res;
  })));
});
