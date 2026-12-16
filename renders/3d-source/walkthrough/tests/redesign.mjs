// checks of the redesign: 4th floor open plan, version 3 (living room seating 13, dining for 10 in the lounge, the theatre walled off with its door moved east); ground floor to the new drawing (rooms, doors, gates, cars)
import {open} from './t.mjs';
const {p,b,log,S}=await open({w:1280,h:720,q:'?fixed&hold'});const w=t=>p.waitForTimeout(t),R=[];const ok=(n,c,x='')=>{R.push((c?'PASS ':'FAIL ')+n+(x?'  ['+x+']':''));};
const sh=async n=>{await p.evaluate(()=>{for(let i=0;i<6;i++)HOUSE.draw(.05)});await w(120);await p.screenshot({path:`${S}/shots/rd_${n}.jpg`,type:'jpeg',quality:86})};
const st=k=>p.evaluate(k=>k.split(',').map(q=>q.split('.').reduce((o,z)=>o?.[z],q.startsWith('X.')?HOUSE:HOUSE.S)).join(','),k);
await p.evaluate(()=>HOUSE.enter(null,4));await w(800);
await p.evaluate(()=>HOUSE.jump('theatre'));await w(1500);ok('theatre jump',await st('room,floor')=='theatre,4',await st('room,floor,x,y'));
ok('bed2 hidden on 4',await p.evaluate(()=>!HOUSE.ROOM.bed2.g.visible&&HOUSE.ROOM.theatre.g.visible));await sh('theatre1');
// no store or washing area on 4: the theatre runs to the outer wall, with 11 recliners on two steps
ok('store and washing area hidden on 4, no store door',await p.evaluate(()=>{const d=Object.values(HOUSE.MOV).find(m=>m.label=='Store door');return !HOUSE.ROOM.store.g.visible&&!HOUSE.ROOM.wash.g.visible&&!d.g.visible&&HOUSE.segs().length==HOUSE.segs().filter(s=>Math.hypot(s[0]-d.pivot[0],s[1]-d.pivot[1])>.01).length}));
await p.evaluate(()=>{HOUSE.lookTo(-7.5,40.5,-7.5,30,-.05)});await w(300);ok('where the store was is theatre',await st('room')=='theatre');
await p.evaluate(()=>{HOUSE.lookTo(-7.5,49.5,-7.5,30,-.05)});await w(300);ok('where the washing area was is theatre',await st('room')=='theatre');
ok('can walk where the store and washing walls were',await p.evaluate(()=>HOUSE.dist(-7.4,45.9)>.8&&HOUSE.dist(-4.0,44)>.8),await p.evaluate(()=>[HOUSE.dist(-7.4,45.9),HOUSE.dist(-4.0,44)].map(v=>v.toFixed(2)).join(' ')));
ok('old washing area walled off from the balcony',await p.evaluate(()=>HOUSE.dist(-7.4,51.95)<.4),await p.evaluate(()=>HOUSE.dist(-7.4,51.95).toFixed(2)));
ok('two steps under the back rows',await p.evaluate(()=>[HOUSE.ground(0,45,0),HOUSE.ground(5,45,0),HOUSE.ground(10,45,0),HOUSE.ground(5,39,0)].join()=='0,0.55,1.1,0'),await p.evaluate(()=>[HOUSE.ground(0,45,0),HOUSE.ground(5,45,0),HOUSE.ground(10,45,0),HOUSE.ground(5,39,0)].join()));
// version 3: 13 seats round two coffee tables in the living room, dining for 10 in the lounge, recliners in the theatre
ok('recliners, living room sofas and dining table block walking',await p.evaluate(()=>[[4.6,45.3],[-1.2,45.3],[-0.5,23.6],[-0.5,32.9],[-7.4,28.3],[8.6,9.25]].every(q=>HOUSE.dist(...q)<.35)),await p.evaluate(()=>[[4.6,45.3],[-1.2,45.3],[-0.5,23.6],[-0.5,32.9],[-7.4,28.3],[8.6,9.25]].map(q=>HOUSE.dist(...q).toFixed(2)).join(' ')));
ok('walkways: theatre aisle, by its door, in front of the screen, up to the door from the living room, by the main door, kitchen side, dining, the way to Dressing room 1',await p.evaluate(()=>[[-0.5,38.0],[9.0,38.2],[-7,44.4],[9.0,34.6],[9.6,28],[-10.2,28],[-1,20.7],[3.8,9.25],[11.8,3.2]].every(q=>HOUSE.dist(...q)>.6)),await p.evaluate(()=>[[-0.5,38.0],[9.0,38.2],[-7,44.4],[9.0,34.6],[9.6,28],[-10.2,28],[-1,20.7],[3.8,9.25],[11.8,3.2]].map(q=>HOUSE.dist(...q).toFixed(2)).join(' ')));
await p.evaluate(()=>{HOUSE.lookTo(11.3,40.0,-11,45.3,-.08)});await w(400);await sh('theatre2');
await p.evaluate(()=>{HOUSE.lookTo(1.2,48.5,18,39,-.06)});await w(400);await sh('theatre3');ok('room at seats',await st('room')=='theatre');
await p.evaluate(()=>{HOUSE.lookTo(-3.6,37.0,-11,46,-.05)});await w(400);await sh('theatre_screen');
await p.evaluate(()=>{HOUSE.lookTo(-9.8,50.2,12,40,-.05)});await w(400);await sh('theatre_rows');
await p.evaluate(()=>{HOUSE.lookTo(12.0,39.2,16.5,41.5,-.05)});await w(400);await sh('theatre_bar');
await p.evaluate(()=>{HOUSE.lookTo(16,48,16,53,-.1)});await w(400);ok('toilet2 still there on 4',await st('room')=='toilet2');
await p.evaluate(()=>HOUSE.doll());await w(2500);await sh('doll4');ok('doll 4',await st('mode')=='doll');
ok('dollhouse cuts the ceilings off the open plan too',await p.evaluate(()=>['living','kitchen','bed1'].every(r=>['lm','vc','tr','ta'].every(q=>HOUSE.ROOM[r].x4[q].defines.CLIP==1))));
await p.click('#tags button[data-r="lounge"]');await w(4200);ok('Lounge name in the dollhouse walks in',await st('mode,room,floor')=='walk,bed1,4'&&!log.some(l=>l.startsWith('PAGEERROR')),await st('mode,room,floor')+' '+log.filter(l=>l.startsWith('PAGEERROR')).length);
// open plan on 4: Bedroom-1 is a lounge, no walls round it and none between the living room and the theatre
await p.evaluate(()=>{HOUSE.undoll();HOUSE.jump('lounge')});await w(1500);ok('lounge jump',await st('room,floor')=='bed1,4',await st('room,floor,x,y'));await sh('open_lounge');
ok('4th floor copies of the living room, kitchen and lounge shown',await p.evaluate(()=>['living','kitchen','bed1'].every(r=>{const c=HOUSE.ROOM[r].g.children;return c.some(m=>m.userData.f4&&m.visible)&&!c.some(m=>m.userData.f4===false&&m.visible)})));
ok('no bedroom furniture, bedroom doors or peninsula wall cupboards on 4',await p.evaluate(()=>{const M=Object.values(HOUSE.MOV),g=M.filter(m=>m.room=='bed1'&&m.label!='Balcony door'||m.label=='Master bedroom door'||m.room=='kitchen'&&m.kind=='cab'&&m.c.x>-1.9&&m.c.z>4.5);return g.length>10&&g.every(m=>!m.g.visible)&&M.find(m=>m.label=='Balcony door'&&m.room=='bed1').g.visible}));
ok('can walk where the Bedroom-1 walls were',await p.evaluate(()=>HOUSE.dist(-.2,16.5)>.8&&HOUSE.dist(8.5,19.2)>.6),await p.evaluate(()=>[HOUSE.dist(-.2,16.5),HOUSE.dist(8.5,19.2)].map(v=>v.toFixed(2)).join(' ')));
ok('wall between the living room and the theatre, a gap in it for the door 10′6″ east, the door shown there and shut',await p.evaluate(()=>{const d=Object.values(HOUSE.MOV).find(m=>m.label=='Bedroom-2 door'),g=HOUSE.segs().find(s=>s[1]==35.67&&s[0]>0);return HOUSE.dist(0,35.56)<.4&&HOUSE.dist(-6,35.56)<.4&&HOUSE.dist(4,35.56)<.4&&HOUSE.dist(9.0,35.56)>.6&&d.g.visible&&d.pivot[0]==7.5&&d.p0[0]==-3&&!!g&&Math.abs(g[2]-10.5)<.01&&Math.abs(g[3]-35.67)<.01}),await p.evaluate(()=>{const d=Object.values(HOUSE.MOV).find(m=>m.label=='Bedroom-2 door');return [HOUSE.dist(0,35.56),HOUSE.dist(-6,35.56),HOUSE.dist(4,35.56),HOUSE.dist(9.0,35.56)].map(v=>v.toFixed(2)).join(' ')+' pivot '+d.pivot+' vis '+d.g.visible+' segs '+JSON.stringify(HOUSE.segs().filter(s=>s[1]==35.67))}));
const walkIn=()=>p.evaluate(()=>{HOUSE.lookTo(9.0,33.4,9.0,45,0);const S=HOUSE.S;S.keys.w=true;for(let i=0;i<70;i++)HOUSE.step(.05);S.keys.w=false;return S.y});
{const y=await walkIn();ok('the shut theatre door stops you in the doorway',y<35.4&&y>34.5,y.toFixed(2))}
await p.evaluate(()=>{HOUSE.toggle(Object.values(HOUSE.MOV).find(m=>m.label=='Bedroom-2 door'),1);for(let i=0;i<60;i++)HOUSE.step(.05)});
{const y=await walkIn();ok('the theatre door opens into the theatre, and you walk through it from the living room',y>39&&await p.evaluate(()=>{const g=HOUSE.segs().find(s=>s[1]==35.67&&s[0]>0);return Math.abs(g[2]-7.5)<.01&&Math.abs(g[3]-38.67)<.01}),y.toFixed(2))}
await p.evaluate(()=>{HOUSE.lookTo(9.0,33.2,9.0,45,-.04)});await w(500);await sh('v3_theatre_door_open');
ok('open between living room, lounge and kitchen; the theatre through its door',await p.evaluate(()=>{const P=HOUSE.PRT();return P.some(q=>q[0]=='living'&&q[1]=='bed1')&&P.some(q=>q[0]=='living'&&q[1]=='theatre'&&q[2]=='Bedroom-2 door')&&P.some(q=>q[0]=='kitchen'&&q[1]=='bed1'&&q[2]===undefined)}));
await p.evaluate(()=>{HOUSE.lookTo(6.0,2.2,1.5,40,-.04)});await w(500);await sh('open_from_lounge');ok('room in the lounge',await st('room')=='bed1');
await p.evaluate(()=>{HOUSE.lookTo(5.2,23.2,4.5,4,-.06)});await w(500);await sh('open_to_lounge');ok('room in the living room half',await st('room')=='living');
await p.evaluate(()=>{HOUSE.lookTo(9.5,48.6,-3,22,-.06)});await w(500);await sh('open_from_theatre');
await p.evaluate(()=>{HOUSE.lookTo(-8.0,9.0,9,12,-.06)});await w(500);await sh('open_kitchen');ok('room in the kitchen',await st('room')=='kitchen');
await p.evaluate(()=>{HOUSE.jump('living')});await w(1500);ok('4th floor living room named, with its seats',await p.evaluate(()=>document.getElementById('lname').textContent=='Living room'&&document.getElementById('lsize').textContent.includes('13 seats')),await p.evaluate(()=>document.getElementById('lname').textContent+' | '+document.getElementById('lsize').textContent));
await p.evaluate(()=>{HOUSE.lookTo(-8.5,28,-11,28,-.05)});await w(600);ok('no dining area label in the living room on 4',await p.evaluate(()=>document.getElementById('lname').textContent=='Living room'),await p.evaluate(()=>document.getElementById('lname').textContent));
await p.evaluate(()=>{HOUSE.jump('lounge')});await w(1500);ok('lounge is the dining room on 4',await p.evaluate(()=>document.getElementById('lname').textContent=='Dining'),await p.evaluate(()=>document.getElementById('lname').textContent));await sh('v3_dining');
await p.evaluate(()=>{HOUSE.lookTo(9.0,38.4,-11,45.3,-.06)});await w(500);await sh('v3_theatre');ok('room by the theatre door, named the home theatre with 11 recliners',await st('room')=='theatre'&&await p.evaluate(()=>document.getElementById('lname').textContent=='Home theatre'&&document.getElementById('lsize').textContent.includes('11 recliners')),await p.evaluate(()=>document.getElementById('lname').textContent+' | '+document.getElementById('lsize').textContent));
await p.evaluate(()=>{HOUSE.lookTo(-9.9,21.0,8,35,-.06)});await w(500);await sh('v3_living_to_theatre_door');
await p.evaluate(()=>{HOUSE.lookTo(9.6,21.3,-6,32,-.06)});await w(500);await sh('v3_living_half');
ok('4th floor jump list and tags: Living and Dining shown, the old dining area hidden',await p.evaluate(()=>{const v=q=>[...document.querySelectorAll(q)].filter(e=>e.style.display!='none').length;return v('#tags button[data-r="living4"]')==1&&v('#tags button[data-r="living"]')==0&&v('#tags button[data-r="dining"]')==0&&v('#tags button[data-r="lounge"]')==1}));
await p.evaluate(()=>{HOUSE.undoll();HOUSE.setFloor(3,true);HOUSE.lookTo(.2,39.6,7.5,48)});await w(800);ok('bed2 back on 3',await st('room')=='bed2'&&await p.evaluate(()=>HOUSE.ROOM.bed2.g.visible&&!HOUSE.ROOM.theatre.g.visible));await sh('bed2_f3');
await p.evaluate(()=>{HOUSE.lookTo(-6,40,-10,41)});await w(300);ok('store back on 3',await st('room')=='store'&&await p.evaluate(()=>HOUSE.ROOM.store.g.visible&&HOUSE.dist(-7.4,45.9)<.4));
ok('Bedroom-1 and its walls back on 3',await p.evaluate(()=>{const c=HOUSE.ROOM.bed1.g.children;return !c.some(m=>m.userData.f4&&m.visible)&&c.some(m=>m.userData.f4===false&&m.visible)&&Object.values(HOUSE.MOV).find(m=>m.label=='Wardrobe').g.visible&&HOUSE.dist(5,19.2)<.4&&HOUSE.dist(0,35.56)<.4}),await p.evaluate(()=>[HOUSE.dist(5,19.2),HOUSE.dist(0,35.56)].map(v=>v.toFixed(2)).join(' ')));
// ground floor, new drawing: 3 cars inside, drawing room, bedroom, 2 toilets, rear setback, Crysta outside
await p.evaluate(()=>{HOUSE.setFloor(0,true);HOUSE.useGrid(0);HOUSE.jump('gyard')});await w(1500);ok('front setback',await st('room')=='gyard',await st('x,y,z'));await sh('g_setback');
for(const[k,r]of[['crysta','street'],['xuv','gpark'],['xev','gpark'],['hycross','gpark'],['util','gpark'],['gdrg','gdrg'],['groom','groom'],['gbath','gbath'],['grear','grear'],['gwc','gwc']]){await p.evaluate(k=>HOUSE.jump(k),k);await w(1400);ok('ground jump '+k,await st('room')==r,await st('room,x,y,z'));await sh('g_'+k)}
const lab=async(x,y,X,Y)=>{await p.evaluate(a=>{HOUSE.lookTo(...a,-.12);HOUSE.S.z=HOUSE.S.sz=HOUSE.ground(a[0],a[1],0)},[x,y,X,Y]);await w(350);return p.evaluate(()=>{const m=HOUSE.pick(0,0);return m&&m.label})};
await p.evaluate(()=>HOUSE.jump('xuv'));await w(1400);
let d=await lab(-1.0,32.4,-1.0,36);ok('drawing room door under the cross',d=='Drawing room door',d);
await p.keyboard.press('KeyE');await w(1500);await p.keyboard.down('KeyW');await w(1400);await p.keyboard.up('KeyW');await w(300);ok('walked into the drawing room',await st('room')=='gdrg',await st('x,y'));await sh('g_walkin');
d=await lab(2.9,32.4,2.9,36);ok('bedroom door under the cross',d=='Bedroom door',d);
d=await lab(11.0,39.1,14,39.1);ok('toilet door from the bedroom',d=='Toilet door',d);
d=await lab(6.5,49.6,6.5,53);ok('sliding door to the rear setback',d=='Sliding door',d);
d=await lab(14.5,55.2,14.5,51);ok('outer toilet door from the rear setback',d=='Outer toilet door',d);
d=await lab(7.3,-6.5,7.3,-12);ok('gate from inside',d=='Gate',d);
d=await lab(1.5,-6.5,1.5,-12);ok('small gate from inside',d=='Small gate',d);
d=await lab(17.4,-6.5,17.4,-12);ok('side gate from inside',d=='Side gate',d);
ok('Crysta is outside, 3 cars inside',await p.evaluate(()=>HOUSE.zoneG(-4.8,-25.3)=='street'&&['gpark','gpark','gpark'].every((z,i)=>HOUSE.zoneG(...[[-7.2,9],[.6,23],[-7.2,25.6]][i])==z)));
await p.evaluate(()=>HOUSE.doll());await w(2500);await sh('doll0');
console.log(R.join('\n'));console.log('log',[...new Set(log)].slice(0,10).join('\n'));await b.close();process.exit(0)
