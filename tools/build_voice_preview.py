"""Builds web/preview/hlas/ (trial copy with voice entry + Claude inbox) from an index.html.
Usage: python3 tools/build_voice_preview.py <index.html>
Same address = same data as the main app. No service worker, no install manifest, shows a banner."""
import os, sys, re
src = sys.argv[1]
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'web', 'preview', 'hlas')
os.makedirs(root, exist_ok=True)
s = open(src, newline='').read()
s = s.replace('<link rel="manifest" href="manifest.webmanifest">', '')
s = s.replace('href="icons/', 'href="../../icons/')
s = re.sub(r'(href|src)="vendor/', r'\1="../../vendor/', s)
s = re.sub(r"(['\"])vendor/", r"\1../../vendor/", s)
s = s.replace("navigator.serviceWorker.register('sw.js')", "Promise.reject('preview')")
banner = ('<div style="background:#2563eb;color:#fff;text-align:center;font:700 13px Inter,sans-serif;padding:8px 12px">'
          'SKÚŠKA: HLASOVÝ ZÁPIS + ZÁPIS OD CLAUDA — tie isté dáta ako ostrá aplikácia. '
          'Na bezpečné skúšanie zapni <button type="button" onclick="activateDemoMode()" style="text-decoration:underline;font-weight:900">Demo</button>. '
          '<a href="../../" style="text-decoration:underline">Späť na ostrú verziu</a></div>')
s = s.replace('<body class="text-slate-800 antialiased min-h-screen flex flex-col">', '<body class="text-slate-800 antialiased min-h-screen flex flex-col">' + banner, 1)
s = s.replace('<title>', '<title>[SKÚŠKA HLAS] ', 1)
open(os.path.join(root, 'index.html'), 'w', newline='').write(s)
print('voice preview written')
