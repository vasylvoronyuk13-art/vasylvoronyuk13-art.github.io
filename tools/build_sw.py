"""Regenerates web/sw.js: list of offline files + cache version (hash of all files).
Run after every change in web/:  python3 tools/build_sw.py"""
import os, hashlib, json
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'web')
files = []
for d, _, fs in os.walk(root):
    for f in fs:
        rel = os.path.relpath(os.path.join(d, f), root).replace(os.sep, '/')
        if rel == 'sw.js' or rel.startswith('.') or rel.startswith('preview/') or rel.endswith('.ttf'):
            continue
        files.append(rel)
files.sort()
h = hashlib.sha1()
for f in files:
    h.update(f.encode()); h.update(open(os.path.join(root, f), 'rb').read())
ver = h.hexdigest()[:10]
shell = ['./'] + [f for f in files if f != 'index.html']
sw = """// Service worker: aplikacia funguje aj bez internetu. Generuje tools/build_sw.py, needitovat rucne.
const CACHE = 'fakturacia-%s';
const SHELL = %s;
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
""" % (ver, json.dumps(shell))
open(os.path.join(root, 'sw.js'), 'w').write(sw)
print('sw.js', ver, len(shell), 'files')
