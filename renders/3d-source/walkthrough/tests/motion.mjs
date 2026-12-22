// menus and flights that move, and the same page for a visitor who asks for less movement
import {open} from './t.mjs';
const ok=(n,v,x='')=>console.log(v?'ok ':'BAD',n,x);
const A=async()=>{const{b,p,log,S:O}=await open({w:1280,h:800});const w=t=>p.waitForTimeout(t),ev=(f,a)=>p.evaluate(f,a);
 await w(900);await p.click('#skip');
 await p.waitForFunction(()=>HOUSE.X.ph=='pick');await w(750);await p.screenshot({path:O+'/shots/motion_lift.jpg',type:'jpeg',quality:85});
 await ev(()=>HOUSE.enter(null,1));await w(500);
 await p.click('#bar button[data-p="p-light"]');await w(450);
 ok('panel at rest',await ev(()=>getComputedStyle(document.getElementById('p-light')).translate)=='none'||await ev(()=>getComputedStyle(document.getElementById('p-light')).translate)=='0px',await ev(()=>getComputedStyle(document.getElementById('p-light')).translate));
 const t=[];await p.click('[data-t="12.4"]');for(let i=0;i<9;i++){t.push(await ev(()=>+HOUSE.S.time.toFixed(2)));await w(200)}ok('the sun moves to noon',t.at(-1)==12.4&&new Set(t).size>3,t.join(' '));ok('menus turned light',await ev(()=>document.body.dataset.light)=='day');
 await p.click('[data-t="21"]');await w(300);await p.click('#tplaysun');const a=await ev(()=>HOUSE.S.time);await w(600);const c=await ev(()=>HOUSE.S.time);ok('play the day takes over from a sweep',c>a&&c-a<1.2&&await ev(()=>!HOUSE.S.sweep),a.toFixed(2)+' '+c.toFixed(2));
 await p.click('[data-t="18.1"]');await w(1800);ok('dusk stops the playing day',await ev(()=>HOUSE.S.time==18.1&&!HOUSE.S.play));
 await p.click('.panel.open .close');await w(300);ok('close button',!await ev(()=>document.querySelector('.panel.open')));
 // back to the building from a turned model: the first frame of the flight must match the last frame of the dollhouse
 await ev(()=>HOUSE.doll(true));await w(500);await p.mouse.move(500,400);await p.mouse.down();await p.mouse.move(760,430,{steps:6});await p.mouse.up();await w(300);
 const pos=()=>ev(()=>{const c=HOUSE.cam().position;return[c.x,c.y,c.z]});const q0=await pos();
 const q1=await ev(async()=>{const c=HOUSE.cam().position,a=c.toArray();document.getElementById('wback').click();for(let i=0;i<30&&c.toArray().join()==a.join();i++)await new Promise(requestAnimationFrame);return c.toArray()});
 const z=await ev(()=>HOUSE.S.floor*HOUSE.H.RS);const d=Math.hypot(q0[0]-q1[0],q0[1]-q1[1],q0[2]+z-q1[2]),d2=Math.hypot(q0[0]-q1[0],q0[1]-q1[1]);ok('no jump when going back out',d2<6,'moved '+d2.toFixed(1)+' ft, height '+(q1[2]-q0[2]).toFixed(1));
 await w(5200);ok('arrives at the building',await ev(()=>HOUSE.X.ph)=='pick');console.log('log',log.slice(0,4).join());await b.close()};
const B=async()=>{const{b,p,log}=await open({w:1280,h:800,calm:1});const w=t=>p.waitForTimeout(t),ev=(f,a)=>p.evaluate(f,a);
 ok('calm: reduced motion is on',await ev(()=>matchMedia('(prefers-reduced-motion:reduce)').matches));await w(1500);ok('calm: straight to the floors',await ev(()=>HOUSE.X.ph)=='pick');
 const c0=await ev(()=>HOUSE.cam().position.toArray().join());await w(700);ok('calm: the building stands still',c0==await ev(()=>HOUSE.cam().position.toArray().join()));
 await p.keyboard.press('Digit2');await w(900);ok('calm: floor opens at once',await ev(()=>HOUSE.S.mode)=='doll');
 await p.click('#wback');await w(900);ok('calm: back at once',await ev(()=>HOUSE.S.mode+HOUSE.X.ph)=='extpick');
 await ev(()=>HOUSE.enter(null,1));await p.click('#bar button[data-p="p-light"]');ok('calm: menus appear without moving',await ev(()=>{const c=getComputedStyle(document.getElementById('p-light'));return Math.max(...c.transitionDuration.split(',').map(parseFloat))<.001&&c.translate=='none'}));await p.click('[data-t="12.4"]');await w(120);ok('calm: time changes at once',await ev(()=>HOUSE.S.time)==12.4);
 await p.click('.panel.open .close');await p.keyboard.down('KeyW');const h=new Set;for(let i=0;i<6;i++){await w(110);h.add(await ev(()=>HOUSE.cam().position.z.toFixed(3)))}await p.keyboard.up('KeyW');ok('calm: no head movement',h.size==1,[...h].join());console.log('log',log.slice(0,4).join());await b.close()};
await Promise.all([A(),B()]);process.exit(0);
