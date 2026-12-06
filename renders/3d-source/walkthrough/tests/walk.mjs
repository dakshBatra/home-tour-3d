// scripted 5-minute visitor: real keys, random wandering, opening doors, jumping rooms, floors, tour; checks for stuck / outside / NaN / errors
import {open} from './t.mjs'; const phone=process.argv[2]=='phone';
const {p,b,log,S}=await open(phone?{phone:true}:{w:1280,h:720});
await p.waitForTimeout(1500);await (phone?p.tap('#skip'):p.click('#skip'));await p.waitForTimeout(2200);await (phone?p.tap('#floors button[data-f="1"]'):p.click('#floors button[data-f="1"]'));await p.waitForFunction(()=>HOUSE.S.mode=='doll',null,{timeout:60000});await p.waitForTimeout(900);await (phone?p.tap('#wwalk'):p.click('#wwalk'));await p.waitForFunction(()=>HOUSE.S.mode=='walk',null,{timeout:30000});await p.waitForTimeout(800);
const st=()=>p.evaluate(()=>{const s=HOUSE.S;return{m:s.mode,x:+s.x.toFixed(2),y:+s.y.toFixed(2),z:+s.z.toFixed(2),f:s.floor,r:s.room,d:+HOUSE.dist(s.x,s.y).toFixed(2),fps:Math.round(s.fps||0),pr:s.pr,c:s.calls,t:s.tris}});
let bad=0;const T0=Date.now(),rooms=new Set();let n=0,seed=7;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};const keys=['KeyW','KeyW','KeyW','KeyA','KeyD','KeyS'];
const JK=await p.evaluate(()=>HOUSE.JUMPK),GK=await p.evaluate(()=>Object.keys(HOUSE.GJ));let fl=0;
while(Date.now()-T0<(+process.argv[3]||300)*1000){n++;const a=rnd();
 if(n%22==21){fl=(fl+1)%5;const f=[3,0,4,0,2][fl];await p.evaluate(f=>{HOUSE.S.lift=null;HOUSE.goLift(f)},f);await p.waitForTimeout(13000)}
 else if(a<.1){const L=await p.evaluate(()=>HOUSE.S.floor)?JK:GK,k=L[Math.floor(rnd()*L.length)];await p.evaluate(k=>HOUSE.jump(k),k);await p.waitForTimeout(900)}
 else if(a<.3){await p.evaluate(()=>{const m=HOUSE.pick(0,0);if(m)HOUSE.toggle(m)});await p.waitForTimeout(900)}
 else if(a<.6){if(phone){const d=(rnd()-.5)*2;await p.evaluate(d=>{HOUSE.S.pad={f:0,t:d>0?1:-1}},d);await p.waitForTimeout(Math.abs(d)*600);await p.evaluate(()=>{HOUSE.S.pad=null})}else{const d=(rnd()-.5)*2.4;await p.keyboard.down(d>0?'ArrowLeft':'ArrowRight');await p.waitForTimeout(Math.abs(d)*500);await p.keyboard.up(d>0?'ArrowLeft':'ArrowRight')}}
 else{if(phone){const pd={f:rnd()<.8?1:-.7,t:(rnd()-.5)*.8},sd=rnd()<.15?(rnd()<.5?'l':'r'):null;await p.evaluate(([pd,sd])=>{HOUSE.S.pad=pd;if(sd)HOUSE.S.tb={[sd]:9}},[pd,sd]);await p.waitForTimeout(700+rnd()*1200);await p.evaluate(()=>{HOUSE.S.pad=null;HOUSE.S.tb={}})}else{const k=keys[Math.floor(rnd()*keys.length)];await p.keyboard.down(k);await p.waitForTimeout(500+rnd()*1500);await p.keyboard.up(k)}}
 const s=await st();rooms.add(s.r+s.f);if(!isFinite(s.x+s.y+s.z)||(s.f?s.x<-12.1||s.x>20.4||s.y<-5.3||s.y>55.3:s.x<-39.8||s.x>49.8||s.y<-49.8||s.y>60.4)||s.d<.18){bad++;console.log('BAD',JSON.stringify(s),a.toFixed(2));await p.screenshot({path:`${S}/shots/bad${bad}.png`});if(bad>8)break}
 if(n%25==0)console.log(Math.round((Date.now()-T0)/1000)+'s',JSON.stringify(s))}
console.log('actions',n,'bad',bad,'rooms',[...rooms].join(' '));console.log('log',[...new Set(log)].slice(0,8).join('\n'));await b.close();process.exit(0)
