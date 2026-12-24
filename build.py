# Baut die Webseiten-Version (index.html) aus der Claude-Artefakt-Version (src/index.html)
import pathlib
root=pathlib.Path(__file__).resolve().parent
s=(root/'src'/'index.html').read_text()
head='<link rel="manifest" href="manifest.webmanifest">\n<link rel="icon" href="favicon-v2-48.png" sizes="48x48">\n<link rel="icon" href="icon-v2-192.png" sizes="192x192">\n<link rel="apple-touch-icon" href="apple-touch-icon-v2.png">\n'
s=s.replace('<meta name="theme-color"',head+'<meta name="theme-color"',1)
s=s.replace('<script>\n{','<script src="config.js"></script>\n<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script>\n<script>\n{',1)
s=s.replace('</body>','<script>if("serviceWorker"in navigator)addEventListener("load",()=>navigator.serviceWorker.register("sw.js").catch(()=>{}))</script>\n</body>',1)
(root/'index.html').write_text(s)
print('ok',len(s))
