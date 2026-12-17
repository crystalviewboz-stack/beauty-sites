// Скриншоты макетов для отправки в Direct: node tools/shot.js
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const dir=path.join(__dirname,'..','previews');const out=path.join(__dirname,'..','shots');
(async()=>{fs.mkdirSync(out,{recursive:true});const b=await chromium.launch();
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});
for(const s of fs.readdirSync(dir)){await p.goto('file://'+path.join(dir,s,'index.html'));
 await p.screenshot({path:path.join(out,s+'.png'),fullPage:true});console.log('shot',s);}
await b.close();})();
