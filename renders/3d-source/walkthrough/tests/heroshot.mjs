import {open} from './t.mjs';import fs from 'fs';
const {p,b,log,S}=await open({w:1280,h:720,q:'?fixed&hold'});
const u=await p.evaluate(async()=>{HOUSE.picking();for(let i=0;i<40;i++){HOUSE.S.t+=.05;HOUSE.drawExt(.05);await new Promise(r=>setTimeout(r,30))}HOUSE.hover(-1);HOUSE.drawExt(.016);return HOUSE.R().domElement.toDataURL('image/png')});
fs.writeFileSync(S+'/shots/hero_live.png',Buffer.from(u.split(',')[1],'base64'));console.log(log.slice(0,4).join('\n'));await b.close();process.exit(0)
