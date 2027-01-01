# Baut die Webseiten-Version (index.html) aus der Claude-Artefakt-Version (src/index.html)
# und die Liste aller Bilder und Musikstücke für das Spielen ohne Internet (offline.json)
import hashlib,json,pathlib,re
root=pathlib.Path(__file__).resolve().parent
s=(root/'src'/'index.html').read_text()
def ersetze(alt,neu):
    global s
    assert alt in s,'nicht gefunden: '+alt[:60]
    s=s.replace(alt,neu,1)
head='<link rel="manifest" href="manifest.webmanifest">\n<link rel="icon" href="favicon-v2-48.png" sizes="48x48">\n<link rel="icon" href="icon-v2-192.png" sizes="192x192">\n<link rel="apple-touch-icon" href="apple-touch-icon-v2.png">\n'
ersetze('<meta name="theme-color"',head+'<meta name="theme-color"')
# Schriften und Anmeldung liegen in lib/, nichts Nötiges kommt von fremden Servern
s,n=re.subn(r'<link rel="preconnect" href="https://fonts\.[^>]*>\n','',s)
s,n=re.subn(r'<link href="https://fonts\.googleapis\.com/[^>]*>','<link href="lib/schrift.css" rel="stylesheet">',s)
assert n==1,'Schriften nicht gefunden'
ersetze('<script>\n{','<script src="config.js"></script>\n<script src="lib/supabase-2.121.0.js"></script>\n<script>\n{')
ersetze('</body>','<script>if("serviceWorker"in navigator)addEventListener("load",()=>navigator.serviceWorker.register("sw.js").catch(()=>{}))</script>\n</body>')
(root/'index.html').write_text(s)
L=[[p.relative_to(root).as_posix(),p.stat().st_size,hashlib.sha1(p.read_bytes()).hexdigest()[:10]] for p in sorted((root/'art').rglob('*')) if p.is_file()]
(root/'offline.json').write_text(json.dumps(L,separators=(',',':')))
print('ok',len(s),len(L),'Dateien',sum(x[1] for x in L)//1000000,'MB')
