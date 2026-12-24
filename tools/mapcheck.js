// Automatische Karten-Prüfung für Glimmwelt: node tools/mapcheck.js [pfad/zu/index.html]
const {chromium}=require('playwright');const path=require('path');
(async()=>{const f=path.resolve(process.argv[2]||'index.html');const b=await chromium.launch();const p=await b.newPage();
const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.goto('file://'+f+'#dev');await p.waitForTimeout(800);
const r=await p.evaluate(()=>{const m=GW.map,H=m.length,W=m[0].length,at=(x,y)=>(m[y]&&m[y][x])||'T',WK='.;,fD=naguOIEQJ',wk=(x,y)=>WK.includes(at(x,y));
 const npc=new Set(GW.NPCS.map(n=>n.x+','+n.y)),free=(x,y)=>wk(x,y)&&!npc.has(x+','+y);const out={hidden:[],npcBad:[],narrow:[],door:[],stuck:[]};
 for(const n of GW.NPCS){if(n.x<0||n.y<0)continue;const nm=(n.tr&&n.tr.name)||(n.lines&&n.lines[0]||'').split(':')[0].slice(0,30);
  if('TY'.includes(at(n.x,n.y+1)))out.hidden.push([n.x,n.y,nm]);
  if(!wk(n.x,n.y))out.npcBad.push([n.x,n.y,nm,at(n.x,n.y)]);
  if(![[0,1],[0,-1],[1,0],[-1,0]].some(([dx,dy])=>free(n.x+dx,n.y+dy))&&!n.tr)out.stuck.push([n.x,n.y,nm])}
 // Engstellen: begehbares Feld mit Breite 1, dessen Gang 2 Felder davor/danach mindestens 3 breit ist
 const span=(x,y,dx,dy)=>{if(!wk(x,y))return 0;let a=0,b=0;while(wk(x-dx*(a+1),y-dy*(a+1))&&a<6)a++;while(wk(x+dx*(b+1),y+dy*(b+1))&&b<6)b++;return a+b+1};
 for(let y=2;y<H-2;y++)for(let x=2;x<W-2;x++){if(!wk(x,y))continue;
  const tr=(a,b)=>'TY'.includes(at(a,b));
  if(at(x,y)===','&&span(x,y,1,0)===1&&(tr(x-1,y)||tr(x+1,y))&&span(x,y-1,1,0)>=3&&span(x,y+1,1,0)>=3)out.narrow.push([x,y,'senkrecht']);
  if(at(x,y)===','&&span(x,y,0,1)===1&&(tr(x,y-1)||tr(x,y+1))&&span(x-1,y,0,1)>=3&&span(x+1,y,0,1)>=3)out.narrow.push([x,y,'waagrecht'])}
 for(let y=0;y<H-1;y++)for(let x=0;x<W;x++)if(at(x,y)==='D'&&!wk(x,y+1))out.door.push([x,y]);
 return out});
let bad=0;const L={hidden:'Person steht vor einem Baum (wird verdeckt)',npcBad:'Person steht auf nicht begehbarem Feld',stuck:'Person ist eingesperrt',narrow:'Engstelle (1 Feld breit zwischen breiteren Wegen)',door:'Tür ohne Weg davor'};
for(const k in L){const v=r[k];bad+=v.length;console.log(`${v.length?'✗':'✓'} ${L[k]}: ${v.length}`);for(const e of v.slice(0,30))console.log('   ',JSON.stringify(e))}
if(errs.length)console.log('Fehler:',errs);await b.close();process.exit(bad?1:0)})();
