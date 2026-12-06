import {open} from './t.mjs';
// On-screen walk pad (phones and tablets): pushes the pad and buttons with real pointer and touch events
// and checks that you walk forward, back, turn, side-step, run, stop on release, and can look with a second finger at the same time.
const [w,h]=(process.argv[2]||'390x664').split('x').map(Number);
const {p,b,log,S}=await open({q:'?fixed',w,h,phone:true,dpr:2});
const res=[];const ok=(c,m)=>{res.push((c?'ok   ':'FAIL ')+m);return c};
await p.evaluate(async()=>{HOUSE.enter(null,1);await new Promise(r=>setTimeout(r,400))});
// stand in an open spot (checked with HOUSE.dist), so there is room to move in every direction
const reset=()=>p.evaluate(()=>{const s=HOUSE.S;s.x=-4;s.y=17.25;s.z=0;s.yaw=Math.PI/2;s.vx=s.vy=0;s.run=false;document.getElementById('run').classList.remove('on')});
const st=()=>p.evaluate(()=>{const s=HOUSE.S;return{x:s.x,y:s.y,yaw:s.yaw,mode:s.mode,pad:s.pad,tb:s.tb}});
const box=id=>p.evaluate(id=>{const r=document.getElementById(id).getBoundingClientRect(),c=getComputedStyle(document.getElementById(id));return{x:r.left+r.width/2,y:r.top+r.height/2,w:r.width,h:r.height,vis:c.display!='none'&&r.width>0}},id);
const rel=(a,c)=>{const dx=c.x-a.x,dy=c.y-a.y,f=Math.cos(a.yaw)*dx+Math.sin(a.yaw)*dy,l=-Math.sin(a.yaw)*dx+Math.cos(a.yaw)*dy;return{f,l,turn:c.yaw-a.yaw}};
const pad=await box('pad');ok(pad.vis,`pad shown in walk mode (${Math.round(pad.w)} px)`);
const R=pad.w/2-6;
async function push(dx,dy,ms){await reset();await p.waitForTimeout(150);const a=await st();await p.mouse.move(pad.x,pad.y);await p.mouse.down();await p.mouse.move(pad.x+dx*R,pad.y+dy*R,{steps:4});await p.waitForTimeout(ms);const mid=await st();await p.mouse.up();await p.waitForTimeout(500);const c=await st();return{m:rel(a,mid),e:rel(a,c),mid,c}}
let r=await push(0,-1,700);ok(r.m.f>2&&Math.abs(r.m.l)<.3&&Math.abs(r.m.turn)<.01,`pad up walks forward (${r.m.f.toFixed(2)} ft, sideways ${r.m.l.toFixed(2)})`);
ok(r.c.pad==null&&r.e.f-r.m.f<1.2,`letting go stops (coasts ${(r.e.f-r.m.f).toFixed(2)} ft)`);
r=await push(0,1,700);ok(r.m.f<-2&&Math.abs(r.m.turn)<.01,`pad down steps back (${r.m.f.toFixed(2)} ft)`);
r=await push(-1,0,700);ok(r.m.turn>.6&&Math.hypot(r.m.f,r.m.l)<.3,`pad left turns left on the spot (${(r.m.turn*57.3).toFixed(0)}°)`);
r=await push(1,0,700);ok(r.m.turn<-.6&&Math.hypot(r.m.f,r.m.l)<.3,`pad right turns right on the spot (${(r.m.turn*57.3).toFixed(0)}°)`);
r=await push(-.7,-.7,900);ok(r.m.turn>.3&&r.m.f>1,`pad up-left walks in a curve (${(r.m.turn*57.3).toFixed(0)}°, ${r.m.f.toFixed(2)} ft)`);
r=await push(0,-.25,700);const slow=r.m.f;r=await push(0,-1,700);ok(slow<r.m.f*.75,`a small push walks slower (${slow.toFixed(2)} vs ${r.m.f.toFixed(2)} ft)`);
r=await push(.1,-.05,500);ok(Math.abs(r.m.f)<.05&&Math.abs(r.m.turn)<.01,'a touch in the middle does nothing');
for(const[id,sg]of[['sl',1],['sr',-1]]){await reset();await p.waitForTimeout(150);const q=await box(id),a=await st();await p.mouse.move(q.x,q.y);await p.mouse.down();await p.waitForTimeout(700);const m=rel(a,await st());await p.mouse.up();await p.waitForTimeout(300);const c=await st();ok(m.l*sg>2&&Math.abs(m.f)<.3&&Object.keys(c.tb||{}).length==0,`${id=='sl'?'Step left':'Step right'} side-steps (${m.l.toFixed(2)} ft sideways) and lets go`)}
{const walk=(await push(0,-1,450)).m.f;const q=await box('run');await p.mouse.click(q.x,q.y);const on=await p.evaluate(()=>HOUSE.S.run);await p.evaluate(()=>{HOUSE.S.x=-4;HOUSE.S.y=17.25;HOUSE.S.yaw=Math.PI/2;HOUSE.S.vx=HOUSE.S.vy=0});await p.waitForTimeout(150);const a=await st();await p.mouse.move(pad.x,pad.y);await p.mouse.down();await p.mouse.move(pad.x,pad.y-R,{steps:4});await p.waitForTimeout(450);const m=rel(a,await st());await p.mouse.up();await p.mouse.click(q.x,q.y);ok(on&&m.f>walk*1.4&&!(await p.evaluate(()=>HOUSE.S.run)),`Run toggles on and off (${m.f.toFixed(2)} vs ${walk.toFixed(2)} ft)`)}
// two fingers: one on the pad walking forward, the other dragging on the picture to look around
{await reset();await p.waitForTimeout(150);const cdp=await p.context().newCDPSession(p);const a=await st();const T=(type,pts)=>cdp.send('Input.dispatchTouchEvent',{type,touchPoints:pts});
 const f1={x:pad.x,y:pad.y,id:1},f2={x:w*.62,y:h*.4,id:2};await T('touchStart',[f1]);await T('touchMove',[{...f1,y:pad.y-R}]);await T('touchStart',[{...f1,y:pad.y-R},f2]);
 for(let i=1;i<=10;i++){await T('touchMove',[{...f1,y:pad.y-R},{...f2,x:f2.x-i*9}]);await p.waitForTimeout(60)}await p.waitForTimeout(300);const m=await st();await T('touchEnd',[]);await p.waitForTimeout(400);const c=await st();
 const mv=Math.hypot(m.x-a.x,m.y-a.y);ok(mv>1.5&&m.yaw-a.yaw>.15&&c.pad==null,`walk with one thumb and look with the other at the same time; dragging left turns left (moved ${mv.toFixed(2)} ft, turned ${((m.yaw-a.yaw)*57.3).toFixed(0)}°)`)}
// one finger on the picture: the view turns the way the finger moves (drag right = turn right, like the pad; drag down = look down)
{const cdp=await p.context().newCDPSession(p);const T=(type,pts)=>cdp.send('Input.dispatchTouchEvent',{type,touchPoints:pts});
 const drag=async(dx,dy)=>{await reset();await p.evaluate(()=>{HOUSE.S.pitch=0});await p.waitForTimeout(150);const a=await p.evaluate(()=>({yaw:HOUSE.S.yaw,pitch:HOUSE.S.pitch}));const f={x:w*.6,y:h*.35,id:3};await T('touchStart',[f]);for(let i=1;i<=10;i++){await T('touchMove',[{...f,x:f.x+dx*i/10,y:f.y+dy*i/10}]);await p.waitForTimeout(30)}await T('touchEnd',[]);await p.waitForTimeout(200);const b=await p.evaluate(()=>({yaw:HOUSE.S.yaw,pitch:HOUSE.S.pitch}));return{turn:(b.yaw-a.yaw)*57.3,tilt:(b.pitch-a.pitch)*57.3}};
 let d=await drag(90,0);ok(d.turn<-10&&Math.abs(d.tilt)<1,`dragging right turns right (${d.turn.toFixed(0)}°)`);
 d=await drag(-90,0);ok(d.turn>10&&Math.abs(d.tilt)<1,`dragging left turns left (${d.turn.toFixed(0)}°)`);
 d=await drag(0,60);ok(d.tilt<-5&&Math.abs(d.turn)<1,`dragging down looks down (${d.tilt.toFixed(0)}°)`);
 d=await drag(0,-60);ok(d.tilt>5&&Math.abs(d.turn)<1,`dragging up looks up (${d.tilt.toFixed(0)}°)`)}
// a tap on the picture still works while the pad is idle, and the pad hides in the dollhouse and the tour
await p.evaluate(()=>{HOUSE.doll(true)});await p.waitForTimeout(400);ok(!(await box('pad')).vis&&!(await box('padr')).vis,'pad hidden in the dollhouse');
await p.evaluate(()=>{HOUSE.undoll?.();});await p.waitForTimeout(300);
await p.evaluate(()=>{HOUSE.startTour?.(0)});await p.waitForTimeout(500);const tm=await st();if(tm.mode=='tour')ok(!(await box('pad')).vis,'pad hidden in the tour');
await p.screenshot({path:`${S}/shots/pad_${w}x${h}.jpg`,type:'jpeg',quality:75});
console.log(`${w}x${h}`);console.log(res.join('\n'));console.log(res.filter(x=>x.startsWith('FAIL')).length?'SOME FAILED':'all pad checks passed');if(log.length)console.log('LOG',[...new Set(log)].join('\n').slice(0,800));await b.close();process.exit(0)
