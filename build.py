# Baut die Webseiten-Version (index.html) aus der Claude-Artefakt-Version (src/index.html)
# und die Liste aller Bilder und Musikstücke für das Spielen ohne Internet (offline.json), dazu die Prüfsummen in sw.js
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
(root/'index.html').write_text(s)
L=[[p.relative_to(root).as_posix(),p.stat().st_size,hashlib.sha1(p.read_bytes()).hexdigest()[:10]] for p in sorted((root/'art').rglob('*')) if p.is_file()]
(root/'offline.json').write_text(json.dumps(L,separators=(',',':')))
# sw.js: Prüfsummen und Versionsname, daran erkennen die Geräte eine neue Version
w=(root/'sw.js').read_text()
F=json.loads(re.search(r'const FILES=(\[.*?\]);',w).group(1).replace("'",'"'))
PR={f:hashlib.sha1((root/f).read_bytes()).hexdigest()[:10] for f in F}
w=re.sub(r'const PR=\{.*?\};',lambda m:'const PR='+json.dumps(PR,separators=(',',':'))+';',w,count=1)
ges=hashlib.sha1((json.dumps(PR)+w.split('const PR=')[1]).encode()).hexdigest()[:8]
w,n=re.subn(r"const C='(glimmwelt-v\d+)[^']*'",lambda m:f"const C='{m[1]}-{ges}'",w,count=1);assert n==1
(root/'sw.js').write_text(w)
print('ok',len(s),len(L),'Dateien',sum(x[1] for x in L)//1000000,'MB')
