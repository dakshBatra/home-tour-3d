// The online version when the connection is slow or drops: node web.mjs <address of a build_web.sh folder being served>
//  early: a floor chosen before its rooms have arrived opens by itself once they are there
//  drop:  the rooms fail to arrive, the visitor is told, and choosing the floor again works
//  lost:  the house itself never arrives, and the page says so
import { createRequire } from 'module';
import os from 'os';
const { chromium } = createRequire(os.homedir() + '/reels-tools/anidoodle-reels/')('playwright-core');
const address = process.argv[2];
const browser = await chromium.launch({
  executablePath: os.homedir() + '/.cache/hyperframes/chrome/chrome-headless-shell/mac_arm-158.0.8127.88/chrome-headless-shell-mac-arm64/chrome-headless-shell',
  args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'],
});
const say = (name, ok, more) => console.log(ok ? 'ok ' : 'BAD', name, more);

async function open(routes) {
  const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage(),
    errors = [];
  page.on('pageerror', e => errors.push(e.message));
  for (const [pattern, handler] of routes) await page.route(pattern, handler);
  await page.goto(address + '?hold', { waitUntil: 'commit' });
  await page.waitForFunction('window.READY', null, { timeout: 40000, polling: 100 });
  return { page, errors, toast: () => page.evaluate(() => { const t = document.getElementById('toast'); return t.classList.contains('show') ? t.textContent : ''; }) };
}
async function early() {
  let go;
  const gate = new Promise(r => (go = r));
  const { page, errors, toast } = await open([['**/geo_later*', async r => { await gate; r.continue(); }]]);
  await page.evaluate(() => { HOUSE.picking(); HOUSE.chooseFloor(2); });
  await page.waitForTimeout(300);
  const waiting = [await toast(), await page.evaluate('HOUSE.X.ph')];
  go();
  await page.waitForFunction('HOUSE.S.mode=="doll"', null, { timeout: 25000 });
  const end = await page.evaluate('[HOUSE.S.floor,HOUSE.S.mode]');
  say('early', /furniture/.test(waiting[0]) && waiting[1] == 'pick' && end[0] == 2 && !(await toast()).includes('furniture') && !errors.length, JSON.stringify({ waiting, end, errors }));
}
async function drop() {
  let broken = true;
  const { page, errors, toast } = await open([['**/s_geo_later*', r => (broken ? r.abort() : r.continue())]]);
  await page.evaluate(() => { HOUSE.picking(); HOUSE.chooseFloor(3); });
  await page.waitForFunction(() => /did not arrive/.test(document.getElementById('toast').textContent), null, { timeout: 15000 });
  const told = await toast();
  broken = false;
  await page.evaluate(() => HOUSE.chooseFloor(3));
  await page.waitForFunction('HOUSE.S.mode=="doll"', null, { timeout: 25000 });
  const meshes = await page.evaluate(() => HOUSE.ROOM.bed2.g.children.length);
  say('drop', /again/.test(told) && !errors.length, JSON.stringify({ told, floor: await page.evaluate('HOUSE.S.floor'), meshes, errors }));
}
async function lost() {
  const { page } = await open([['**/geo.*', r => r.abort()]]);
  const text = await page.evaluate(() => document.getElementById('err').hidden ? '' : document.getElementById('errt').textContent);
  say('lost', /internet/.test(text), text);
}
await Promise.all([early(), drop(), lost()].map(p => p.catch(e => say('test', false, e.message))));
await browser.close();
