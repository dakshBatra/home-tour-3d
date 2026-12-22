// the whole visit with the keyboard alone, and what a screen reader is told
import {open} from './t.mjs';
const {p,b,log}=await open({w:1280,h:800});const ok=(n,v,x='')=>console.log(v?'ok ':'BAD',n,x),w=t=>p.waitForTimeout(t),ev=(f,a)=>p.evaluate(f,a),K=k=>p.keyboard.press(k);
const at=()=>ev(()=>{const e=document.activeElement;return e.id||e.dataset?.f||e.dataset?.k||e.dataset?.p||e.tagName});
await w(900);await K('Enter');await p.waitForFunction(()=>HOUSE.X.ph=='pick');await w(300);
ok('Enter skips the flight, focus is on a floor',await ev(()=>!!document.activeElement.closest('#floors')),await at());
await K('Tab');ok('Tab goes down the list and lights up the floor',await ev(()=>HOUSE.X.hov==+document.activeElement.dataset.f),await at());
await ev(()=>document.querySelector('#floors [data-f="2"]').focus());await K('Enter');await p.waitForFunction(()=>HOUSE.S.mode=='doll',null,{timeout:20000});await w(300);
ok('floor opens, focus is on Walk in',await at()=='wwalk',await ev(()=>document.getElementById('whobox').getAttribute('aria-labelledby')+': '+who.textContent));
const cam=()=>ev(()=>({...HOUSE.S.doll}));const a=await cam();await p.keyboard.down('ArrowLeft');await w(500);await p.keyboard.up('ArrowLeft');const c=await cam();ok('left arrow turns the model',Math.abs(c.az-a.az)>.3,(c.az-a.az).toFixed(2));
await p.keyboard.down('ArrowUp');await w(400);await p.keyboard.up('ArrowUp');const d=await cam();ok('up arrow tilts it',Math.abs(d.el-c.el)>.1,(d.el-c.el).toFixed(2));
await p.keyboard.down('Equal');await w(500);await p.keyboard.up('Equal');const e=await cam();ok('plus comes closer',e.r<d.r*.8,d.r.toFixed(0)+' to '+e.r.toFixed(0));await p.keyboard.down('Minus');await w(400);await p.keyboard.up('Minus');ok('minus goes back',(await cam()).r>e.r*1.1);
await K('Enter');await p.waitForFunction(()=>HOUSE.S.mode=='walk',null,{timeout:9000});await w(200);ok('Walk in: focus is on the house',await at()=='view');
const x=await ev(()=>[HOUSE.S.x,HOUSE.S.y]);await p.keyboard.down('KeyW');await w(600);await p.keyboard.up('KeyW');ok('W walks',await ev(([x,y])=>Math.hypot(HOUSE.S.x-x,HOUSE.S.y-y)>1,x));
ok('room name is announced',await ev(()=>{const l=document.getElementById('label');return l.getAttribute('aria-live')=='polite'&&l.textContent.length>5}),await ev(()=>label.textContent));
for(let i=0;i<8&&await at()!='p-jump';i++)await K('Tab');ok('Tab reaches the menu',await at()=='p-jump');
await K('Enter');await w(350);ok('menu opens with the focus inside, on a room',await ev(()=>!!document.activeElement.closest('#p-jump .scroll')),await at());
ok('the room you are in is marked',await ev(()=>document.querySelectorAll('#jlist [aria-current=location]').length==1),await ev(()=>document.querySelector('#jlist [aria-current]')?.textContent));
await K('Escape');await w(300);ok('Escape closes it, focus back on its button',await at()=='p-jump'&&!await ev(()=>document.querySelector('.panel.open')));
await ev(()=>document.querySelector('#bar [data-p=p-light]').focus());await K('Enter');await w(300);await ev(()=>document.getElementById('time').focus());await K('ArrowRight');ok('time slider speaks the time',/\d+:\d\d (am|pm)/.test(await ev(()=>document.getElementById('time').getAttribute('aria-valuetext'))),await ev(()=>document.getElementById('time').getAttribute('aria-valuetext')));
await ev(()=>document.querySelector('[data-lights=on]').click());ok('lamp choice says which is on',await ev(()=>[...document.querySelectorAll('[data-lights]')].map(b=>b.getAttribute('aria-pressed')).join())=='false,true,false');
await K('Escape');ok('every button and slider has a name',await ev(()=>[...document.querySelectorAll('button,input')].every(e=>(e.getAttribute('aria-label')||e.textContent).trim())));
ok('one h1, in a page with main and nav',await ev(()=>document.querySelectorAll('h1').length==1&&document.querySelectorAll('main').length==1&&document.querySelectorAll('nav').length==1));
await p.mouse.click(640,300);await w(200);await ev(()=>HOUSE.toBuilding());await w(1200);ok('after a click the focus stays out of the way',!await ev(()=>document.activeElement.closest('#floors')),await at());
console.log('log',[...new Set(log)].slice(0,5).join('\n'));await b.close();process.exit(0)
