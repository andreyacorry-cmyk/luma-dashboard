const { chromium } = require('playwright'); const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+path.join(__dirname,'planner.html'));await p.evaluate(()=>document.fonts.ready);
const r=await p.evaluate(()=>[...document.querySelectorAll('.page')].map((pg,i)=>{const c=pg.querySelector('.content');if(!c)return [i+1,'-'];
const cb=c.getBoundingClientRect();let m=0;c.querySelectorAll('*').forEach(e=>{const r=e.getBoundingClientRect();if(r.height>0)m=Math.max(m,r.bottom)});return [i+1,Math.round(cb.bottom-m)]}));
console.log(r.map(x=>x.join(':')).join('  '));await b.close();})();
