// Gets the packed house. Offline, every file sits inside the page as text. Online, they are separate downloads.

const WEB = window.FILES; // set by web.js, only in the online version

function b64(id) {
  const e = $('d-' + id),
    s = atob(e.textContent.trim());
  e.remove(); // the text is no longer needed: free its memory
  const n = s.length,
    a = new Uint8Array(n);
  for (let i = 0; i < n; i++) a[i] = s.charCodeAt(i);
  return a;
}
const has = id => (WEB ? WEB.has(id) : !!$('d-' + id));
// one packed file; each can be asked for once
const bytes = async id => (WEB ? WEB.get(id) : b64(id));
async function inflate(a) {
  return new Uint8Array(
    await new Response(new Blob([a]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer(),
  );
}
async function table(id) {
  if (WEB) return JSON.parse(new TextDecoder().decode(await bytes(id)));
  const e = $('d-' + id),
    t = e.textContent;
  e.remove();
  return JSON.parse(t);
}
async function bmp(id) {
  return await createImageBitmap(new Blob([await bytes(id)], { type: 'image/webp' }), {
    colorSpaceConversion: 'none',
    premultiplyAlpha: 'none',
  });
}
// Online, light maps and textures come in up to three sizes: _s small, for the first view; _m a good one for phones;
// and the full one. Offline there is only the full one.
const small = id => (has(id + '_s') ? id + '_s' : id),
  sharp = id => (TOUCH && has(id + '_m') ? id + '_m' : id);
