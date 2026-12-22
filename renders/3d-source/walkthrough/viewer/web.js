// Runs first in the online version: starts the downloads the first view needs while the page is still being read,
// and hands the files to the viewer (src/download.js). FILE_LIST is filled in by build_web.py: name -> [address, size, first].
window.FILES = (list => {
  const started = {};
  let total = 0,
    arrived = 0;
  async function load(id, tries = 3) {
    const [url, , first] = list[id];
    let got = 0;
    try {
      const r = await fetch(url, { priority: first ? 'auto' : 'low' });
      if (!r.ok) throw Error(`${url}: ${r.status}`);
      const parts = [],
        reader = r.body.getReader();
      for (let p; !(p = await reader.read()).done; ) {
        parts.push(p.value);
        got += p.value.length;
        if (first) DL((arrived += p.value.length) / total);
      }
      return new Uint8Array(await new Blob(parts).arrayBuffer());
    } catch (e) {
      if (first) arrived -= got;
      if (tries < 2) throw Error('Part of the house did not arrive. Please check your internet and reload the page.', { cause: e });
      await new Promise(f => setTimeout(f, 1200));
      return load(id, tries - 1);
    }
  }
  for (const id in list) if (list[id][2]) total += list[id][1];
  for (const id in list)
    if (list[id][2]) {
      started[id] = load(id);
      started[id].catch(() => {}); // the viewer reports it when it asks for the file
    }
  return {
    has: id => id in list,
    get(id) {
      const p = started[id] || load(id);
      delete started[id];
      return p;
    },
  };
})(FILE_LIST);
