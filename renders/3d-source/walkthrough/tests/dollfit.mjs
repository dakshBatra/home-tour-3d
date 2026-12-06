import {open} from './t.mjs';
// Dollhouse framing at phone, tablet and desktop sizes: every room label must sit on screen, clear of the info panel and the menu bar.
const SZ=[['ph',390,664],['ph',440,810],['ph',375,560],['ph',360,640],['ph',956,376],['ph',844,340],['ph',667,325],['ph',956,330],['ph',640,300],['ph',740,360],['ph',768,1024],['ph',820,1180],['ph',1024,768],['ph',1180,820],['pc',1280,720],['pc',1440,810],['pc',1920,1000],['pc',1100,640],['pc',1100,450]];
const only=process.argv[2];let bad=0;
for(const[k,w,h]of SZ){if(only&&!only.split(',').includes(`${w}x${h}`))continue;const{p,b,S,log}=await open({q:'?fixed&hold',w,h,phone:k=='ph',dpr:1});const res=[];
 for(const[f,top]of[[0,0],[2,0],[4,0],[2,1]]){const r=await p.evaluate(([f,top])=>{window.requestAnimationFrame=()=>0;HOUSE.enter(null,f);HOUSE.doll(top?undefined:true);for(let i=0;i<25;i++){HOUSE.step(.05);HOUSE.draw(.05)}
   const R=e=>{const q=e.getBoundingClientRect();return q.width&&q.height?q:null},wb=R(document.getElementById('whobox')),br=R(document.getElementById('bar')),W=innerWidth,H=innerHeight,hit=(a,b)=>b&&a.left<b.right&&a.right>b.left&&a.top<b.bottom&&a.bottom>b.top,out=[];
   for(const t of document.querySelectorAll('#tags button')){const q=R(t);if(!q||getComputedStyle(t).display=='none'||getComputedStyle(t).visibility=='hidden'||+getComputedStyle(t).opacity<.05)continue;const why=hit(q,wb)?'panel':hit(q,br)?'bar':q.left<0||q.top<0||q.right>W||q.bottom>H?'offscreen':'';if(why)out.push(t.textContent.trim().slice(0,18)+':'+why)}
   const n=[...document.querySelectorAll('#tags button')].filter(t=>R(t)&&getComputedStyle(t).display!='none').length;return{n,out,r:Math.round(HOUSE.S.doll.r)}},[f,top]);
  res.push(`f${f}${top?'top':''} r${r.r} tags${r.n}${r.out.length?' BAD '+r.out.join(' | '):' ok'}`);if(r.out.length)bad++;
  await p.waitForTimeout(700);await p.evaluate(()=>{for(let i=0;i<3;i++)HOUSE.draw(.05)});await p.screenshot({path:`${S}/shots/fit_${w}x${h}_${f}${top?'t':''}.jpg`,type:'jpeg',quality:70})}
 console.log(`${w}x${h} ${k}:`,res.join('  ;  '),log.length?'\n  LOG '+log.join('; ').slice(0,300):'');await b.close()}
console.log(bad?`${bad} framings with covered labels`:'all framings clear');process.exit(0)
