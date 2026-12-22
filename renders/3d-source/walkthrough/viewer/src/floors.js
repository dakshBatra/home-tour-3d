// Floor names and moving from one floor to another.

const ORD = ['Ground', '1st', '2nd', '3rd', '4th'],
  FT = f => (f ? ORD[f] + ' floor' : 'Ground floor'),
  // the map caption: on a very short screen the box is too narrow for 'Ground floor' or 'Lift ▲ Ground', so the words in .fw hide there (CSS)
  MAPF = t => {
    $('floor').innerHTML = t
      .replace(/^Lift /, '<span class=fw>Lift </span>')
      .replace(/ floor$/, '<span class=fw> floor</span>');
  };
function setFloor(f, quiet) {
  f = clamp(f, 0, 4);
  if (f == S.floor) return;
  S.floor = f;
  for (const m of MV_BY['Bedroom-2 door'] || []) pose(m);
  if (f) setPano(f);
  useGrid(f == 4 ? 2 : f || S.z > 1.3 ? 1 : 0);
  capsF(f);
  f4ui();
  SEG = segs();
  copies();
  showKey = '';
  U.shadowDirty = true;
  MAPF(FT(f));
  document.body.classList.toggle('ground', !f);
  document.querySelectorAll('[data-floor]').forEach(b => b.classList.toggle('on', +b.dataset.floor == f));
  miniInit();
  if (!quiet) toast(FT(f) + ': ' + OWN[f]);
  for (const r of ['fbal', 'rbal', 'bed1', 'bed2', 'kitchen', 'living', 'dress1', 'theatre']) ROOM[r].dirty = true;
}
