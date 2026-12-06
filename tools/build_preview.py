"""Builds web/preview/ (a trial copy of the app) from another index.html.
Usage: python3 tools/build_preview.py <index.html> <app.css>
The preview runs on the same address, so it works with the same data as the main app.
It has no service worker and no install manifest, and shows a banner."""
import os, sys, re
src, css = sys.argv[1], sys.argv[2]
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'web', 'preview')
os.makedirs(os.path.join(root, 'vendor'), exist_ok=True)
s = open(src, newline='').read()
s = s.replace('<link rel="manifest" href="manifest.webmanifest">', '')
s = s.replace('href="icons/', 'href="../icons/')
s = re.sub(r'(href|src)="vendor/(?!app\.css)', r'\1="../vendor/', s)
s = re.sub(r"(['\"])vendor/(?!app\.css)", r"\1../vendor/", s)
s = s.replace("navigator.serviceWorker.register('sw.js')", "Promise.reject('preview')")
banner = ('<div style="background:#7c3aed;color:#fff;text-align:center;font:700 13px Inter,sans-serif;padding:8px 12px">'
          'SKÚŠOBNÁ VERZIA — pracuje s tými istými dátami ako ostrá aplikácia. '
          'Na bezpečné skúšanie zapni <button type="button" onclick="activateDemoMode()" style="text-decoration:underline;font-weight:900">Demo</button>. '
          '<a href="../" style="text-decoration:underline">Späť na ostrú verziu</a></div>')
s = s.replace('<body class="text-slate-800 antialiased min-h-screen flex flex-col">', '<body class="text-slate-800 antialiased min-h-screen flex flex-col">' + banner, 1)
s = s.replace('<title>', '<title>[SKÚŠKA] ', 1)
open(os.path.join(root, 'index.html'), 'w', newline='').write(s)
open(os.path.join(root, 'vendor', 'app.css'), 'w').write(open(css).read())
print('preview written')
