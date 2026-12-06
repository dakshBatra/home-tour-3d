// checks of the redesign: 4th floor theatre; ground floor to the new drawing (rooms, doors, gates, cars)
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
await p.evaluate(()=>{HOUSE.lookTo(11.3,40.0,-11,45.3,-.08)});await w(400);await sh('theatre2');
await p.evaluate(()=>{HOUSE.lookTo(1.2,48.5,18,39,-.06)});await w(400);await sh('theatre3');ok('room at seats',await st('room')=='theatre');
await p.evaluate(()=>{HOUSE.lookTo(-3.6,37.0,-11,46,-.05)});await w(400);await sh('theatre_screen');
await p.evaluate(()=>{HOUSE.lookTo(-9.8,50.2,12,40,-.05)});await w(400);await sh('theatre_rows');
await p.evaluate(()=>{HOUSE.lookTo(12.0,39.2,16.5,41.5,-.05)});await w(400);await sh('theatre_bar');
await p.evaluate(()=>{HOUSE.lookTo(16,48,16,53,-.1)});await w(400);ok('toilet2 still there on 4',await st('room')=='toilet2');
await p.evaluate(()=>HOUSE.doll());await w(2500);await sh('doll4');ok('doll 4',await st('mode')=='doll');
await p.evaluate(()=>{HOUSE.undoll();HOUSE.setFloor(3,true);HOUSE.lookTo(.2,39.6,7.5,48)});await w(800);ok('bed2 back on 3',await st('room')=='bed2'&&await p.evaluate(()=>HOUSE.ROOM.bed2.g.visible&&!HOUSE.ROOM.theatre.g.visible));await sh('bed2_f3');
await p.evaluate(()=>{HOUSE.lookTo(-6,40,-10,41)});await w(300);ok('store back on 3',await st('room')=='store'&&await p.evaluate(()=>HOUSE.ROOM.store.g.visible&&HOUSE.dist(-7.4,45.9)<.4));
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
