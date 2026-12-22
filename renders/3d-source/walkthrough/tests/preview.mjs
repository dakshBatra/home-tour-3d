// Makes viewer/poster/preview.jpg: the picture people see when the link is shared (1200 x 630).
// Usage: PAGE=<built page> node tests/preview.mjs
import fs from 'fs';import path from 'path';import {fileURLToPath} from 'url';import {open} from './t.mjs';
const out=path.join(path.dirname(fileURLToPath(import.meta.url)),'../viewer/poster/preview.jpg');
const {p,b,log}=await open({w:1200,h:630,q:'?fixed&hold'});
await p.addStyleTag({content:'#pickbox,#ov,#ftag,#skip,#fade{display:none!important}*{transition:none!important;animation:none!important}#brand{left:64px!important;top:auto!important;bottom:60px;width:470px;font-size:78px!important;line-height:1.02!important;text-shadow:none!important}main::after{content:"";position:fixed;inset:0;background:linear-gradient(90deg,rgba(12,12,22,.82),rgba(12,12,22,0) 58%)}#brand{z-index:2}'});
await p.evaluate(()=>{HOUSE.opening();HOUSE.picking();HOUSE.C.hero=()=>({x:-17,y:0,z:30.5,az:-Math.PI/2-.12,el:.045,r:104,fov:46});for(let i=0;i<60;i++)HOUSE.draw(.05)});
await p.waitForTimeout(1600);await p.evaluate(()=>{for(let i=0;i<4;i++)HOUSE.draw(.05)});
await p.screenshot({path:out,type:'jpeg',quality:84});console.log(out,(fs.statSync(out).size/1024).toFixed(0)+' KB',log.slice(0,3).join());await b.close();
