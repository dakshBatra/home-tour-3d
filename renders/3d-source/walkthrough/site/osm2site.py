# Turns an OpenStreetMap extract around the house into the street layout that real.py builds (feet, model axes:
# x along our street, +x towards the south-west end; y across it, +y into the house; our gate line is y -10.37).
# Run with Blender's own Python (it has numpy):
#   <blender python> osm2site.py map.osm LAT LON CAMX real_street.json
# LAT LON: the Street View point on the road in front of the house. The road nearest to it becomes our street.
# CAMX: where that point is along the street in the model (feet). The coordinates are not written to the output.
# Roads, parks and the few mapped buildings come from the map. Plots along every road are laid out here, because
# the houses on most streets are not mapped: same width as ours on our street, back to back between parallel roads.
import sys, math, json, xml.etree.ElementTree as ET
import numpy as np
src, LAT0, LON0, CAMX, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
FT = 3.28084
GATE, FAR = -10.37, -43.2                      # our boundary line and the one across the road: a 33 ft right of way
ROWC = (GATE+FAR)/2
PW, PX0, PD = 33.17, -12.15, 68.37             # our plot: width, north-east edge, depth (gate line to rear wall)
KY = 111132.954-559.822*math.cos(2*math.radians(LAT0))
KX = 111412.84*math.cos(math.radians(LAT0))-93.5*math.cos(3*math.radians(LAT0))
r = ET.parse(src).getroot()
N = {n.get('id'): np.array(((float(n.get('lon'))-LON0)*KX, (float(n.get('lat'))-LAT0)*KY)) for n in r.iter('node')}
WAYS = []
for w in r.iter('way'):
    t = {g.get('k'): g.get('v') for g in w.iter('tag')}
    p = [N[nd.get('ref')] for nd in w.iter('nd') if nd.get('ref') in N]
    if len(p) > 1: WAYS.append((w.get('id'), t, np.array(p)))
RD = {'residential': (33, 19), 'unclassified': (33, 19), 'living_street': (26, 14), 'tertiary': (60, 34), 'service': (22, 12)}
def roadw(t):
    h = t.get('highway')
    if h in ('secondary', 'primary', 'trunk'): return (34, 24) if t.get('oneway') == 'yes' else (80, 48)
    return RD.get(h)
# ---- our street: the residential road nearest the Street View point
best = None
for wid, t, p in WAYS:
    if t.get('highway') not in ('residential', 'unclassified', 'living_street'): continue
    for a, b in zip(p[:-1], p[1:]):
        d = b-a; L = np.hypot(*d); s = np.clip(-(a@d)/L/L, 0, 1); q = a+d*s; e = np.hypot(*q)
        if best is None or e < best[0]: best = (e, wid, d/L, q)
_, OURW, v, q0 = best
B = math.degrees(math.atan2(v[0], v[1])) % 180          # bearing of the street, 0..180
ax = np.array((math.sin(math.radians(B+180)), math.cos(math.radians(B+180))))   # model +x
ay = np.array((math.sin(math.radians(B+90)), math.cos(math.radians(B+90))))     # model +y, towards the house
s0 = ay@q0
def M(p): return np.stack([CAMX+(p@ax)*FT, ROWC+(p@ay-s0)*FT], -1)
print('street bearing %.1f, Street View point %.1f m off the centre line' % (B, -s0))
# ---- raster of what is where, 1.5 ft cells
G, E = 1.5, 1150.0; n = int(2*E/G)
cx = (np.arange(n)+.5)*G-E
C = np.zeros((n, n), 'u1')          # [row y, col x]; 0 open ground, 1 plot, 2 park, 3 park path, 6 mapped building, 8 verge, 9 carriageway, 10 ours
def win(lo, hi):
    i0 = max(0, int((lo[0]+E)/G)); i1 = min(n, int((hi[0]+E)/G)+2); j0 = max(0, int((lo[1]+E)/G)); j1 = min(n, int((hi[1]+E)/G)+2)
    return i0, i1, j0, j1
def seg(a, b, w, val, only=None):
    i0, i1, j0, j1 = win(np.minimum(a, b)-w, np.maximum(a, b)+w)
    if i0 >= i1 or j0 >= j1: return
    X, Y = np.meshgrid(cx[i0:i1], cx[j0:j1]); d = b-a; L2 = d@d+1e-9
    s = np.clip(((X-a[0])*d[0]+(Y-a[1])*d[1])/L2, 0, 1); dist = np.hypot(X-a[0]-s*d[0], Y-a[1]-s*d[1])
    m = dist <= w/2; sub = C[j0:j1, i0:i1]
    if only is not None: m &= np.isin(sub, only)
    sub[m] = np.maximum(sub[m], val)
def inpoly(P, X, Y):
    ins = np.zeros(X.shape, bool); k = len(P)
    for i in range(k):
        (x1, y1), (x2, y2) = P[i], P[(i+1) % k]
        c = ((y1 > Y) != (y2 > Y)) & (X < (x2-x1)*(Y-y1)/((y2-y1) or 1e-9)+x1); ins ^= c
    return ins
def poly(P, val, force=False):
    i0, i1, j0, j1 = win(P.min(0), P.max(0))
    if i0 >= i1 or j0 >= j1: return np.zeros(0, bool), (0, 0, 0, 0)
    X, Y = np.meshgrid(cx[i0:i1], cx[j0:j1]); m = inpoly(P, X, Y); sub = C[j0:j1, i0:i1]
    if val is not None: sub[m] = val if force else np.maximum(sub[m], val)
    return m, (i0, i1, j0, j1)
PARKS, BLDG, ROADS = [], [], []
for wid, t, p in WAYS:
    P = M(p)
    if t.get('leisure') in ('park', 'garden', 'playground') or t.get('landuse') in ('grass', 'recreation_ground') and len(P) > 3:
        poly(P, 2); PARKS.append({'pts': P.round(1).tolist(), 'name': t.get('name', '')})
for wid, t, p in WAYS:
    P = M(p)
    if 'building' in t and len(P) > 3: poly(P, 6); BLDG.append({'pts': P.round(1).tolist(), 'f': int(t.get('building:levels', 0) or 0)})
for wid, t, p in WAYS:
    P = M(p); h = t.get('highway')
    if h in ('footway', 'path', 'pedestrian'):
        for a, b in zip(P[:-1], P[1:]): seg(a, b, 6, 3, only=(2, 3))
        continue
    rw = roadw(t)
    if not rw: continue
    ROADS.append({'pts': P.round(1).tolist(), 'row': rw[0], 'cw': rw[1], 'ours': wid == OURW})
    for a, b in zip(P[:-1], P[1:]): seg(a, b, rw[0], 8); seg(a, b, rw[1], 9)
# our street near the house is built by hand in real.py: keep it, our plot and its rear out of the raster
NX0, NX1 = -260.0, 270.0
def rect(x0, x1, y0, y1, val, force=True):
    i0, i1, j0, j1 = win(np.array((x0, y0)), np.array((x1, y1))); i1 -= 1; j1 -= 1
    X, Y = np.meshgrid(cx[i0:i1], cx[j0:j1]); m = (X >= x0) & (X <= x1) & (Y >= y0) & (Y <= y1); sub = C[j0:j1, i0:i1]
    sub[m] = val if force else np.maximum(sub[m], val)
rect(PX0, PX0+PW, GATE, GATE+PD, 10)
# ---- plots
rng = np.random.default_rng(14)
PLOTS = []
def cells(c, u, w, d):      # plot rectangle: front centre c, u along the road, depth inwards along nn
    nn = np.array((-u[1], u[0])); P = np.array([c-u*w/2, c+u*w/2, c+u*w/2+nn*d, c-u*w/2+nn*d]); return P
def try_plot(c, u, w, d, ours=False, strict=.03):
    P = cells(c, u, w, d); m, (i0, i1, j0, j1) = poly(P, None)
    if not m.size or not m.any(): return False
    sub = C[j0:j1, i0:i1][m]; tot = sub.size
    bad = np.isin(sub, (2, 3, 6, 8, 9, 10)).sum(); pl = (sub == 1).sum()
    if bad > tot*strict or pl > tot*.08: return False
    C[j0:j1, i0:i1][m & (C[j0:j1, i0:i1] == 0)] = 1
    nn = np.array((-u[1], u[0])); ang = math.atan2(-nn[1], -nn[0])   # the way the plot's front faces
    PLOTS.append({'c': (c+nn*d/2).round(2).tolist(), 'a': round(ang, 4), 'w': round(w, 2), 'd': round(d, 2), 'ours': ours})
    return True
def depth(f, nn):
    for k in range(1, 150):
        q = f+nn*(k*G); i = int((q[0]+E)/G); j = int((q[1]+E)/G)
        if not (0 <= i < n and 0 <= j < n): return 70
        v = C[j, i]
        if v in (8, 9): return min(85, k*G/2-.5)
        if v in (1, 10): return min(85, k*G-1)
        if v in (2, 3, 6): return min(85, k*G-2)
    return 70
# our street first: the same plot width as ours, lined up with our plot, both sides
for side in (1, -1):
    y0 = GATE if side == 1 else FAR
    for k in range(-9, 10):
        x0 = PX0+k*PW
        if side == 1 and k == 0: continue
        if x0 < NX0-40 or x0+PW > NX1+40: continue
        u = np.array((1., 0.)) if side == 1 else np.array((-1., 0.))   # nn = (-u_y, u_x) points into the plot
        c = np.array((x0+PW/2, y0)); d = PD if side == 1 else depth(c+np.array((0, -1.)), np.array((0, -1.)))
        if d >= 30: try_plot(c, u, PW, d, ours=True)
PLOTS.append({'c': [PX0+PW/2, GATE+PD/2], 'a': round(math.atan2(-1, 0), 4), 'w': PW, 'd': PD, 'ours': True, 'self': True})
# then every other road, nearest first
segs = []
for R_ in ROADS:
    P = np.array(R_['pts'])
    for a, b in zip(P[:-1], P[1:]):
        L = np.hypot(*(b-a))
        if L > 25: segs.append((np.hypot(*((a+b)/2-np.array((4, 20)))), a, b, L, R_['row']))
segs.sort(key=lambda s: s[0])
WS = (26.25, 33.17, 33.17, 40.0, 50.0)
for i, (_, a, b, L, row) in enumerate(segs):
    u = (b-a)/L
    for side in (1, -1):
        uu = u*side; aa = a if side == 1 else b; nn = np.array((-uu[1], uu[0]))
        w = WS[(i*7+(side > 0)*3) % len(WS)]; t = (L % w)/2+w/2
        while t <= L-w/2+.1:
            c = aa+uu*t+nn*(row/2+.8); d = depth(c+nn, nn)
            if d >= 30: try_plot(c, uu, w, d)
            t += w
print('plots', len(PLOTS), 'mapped buildings', len(BLDG), 'parks', len(PARKS), 'roads', len(ROADS))
# ---- trees: in the parks on a loose grid, along the verges now and then
TREES = []
for pk in PARKS:
    P = np.array(pk['pts']); lo, hi = P.min(0), P.max(0); sp = 34
    for x in np.arange(lo[0]+sp/2, hi[0], sp):
        for y in np.arange(lo[1]+sp/2, hi[1], sp):
            q = np.array((x, y))+rng.uniform(-sp*.35, sp*.35, 2); i = int((q[0]+E)/G); j = int((q[1]+E)/G)
            if 0 <= i < n and 0 <= j < n and C[j, i] == 2 and rng.random() < .8: TREES.append([round(q[0], 1), round(q[1], 1), round(rng.uniform(22, 38), 1), round(rng.uniform(7, 12), 1), 'park'])
for R_ in ROADS:
    P = np.array(R_['pts'])
    for a, b in zip(P[:-1], P[1:]):
        L = np.hypot(*(b-a)); u = (b-a)/(L+1e-9); nn = np.array((-u[1], u[0]))
        for t in np.arange(20, L, 46):
            for s in (1, -1):
                if rng.random() < .22:
                    q = a+u*t+nn*s*(R_['row']/2-2.5); i = int((q[0]+E)/G); j = int((q[1]+E)/G)
                    if 0 <= i < n and 0 <= j < n and C[j, i] == 8 and not (NX0 < q[0] < NX1 and FAR-2 < q[1] < GATE+2): TREES.append([round(q[0], 1), round(q[1], 1), round(rng.uniform(18, 30), 1), round(rng.uniform(5.5, 9), 1), 'verge'])
# ---- ground tiles: runs of one kind per row, merged down the rows (our street near the house is left out)
rect(NX0, NX1, FAR, GATE, 0)
TILES = []; openr = {}
for j in range(n):
    row = C[j]; runs = {}
    k = 0
    while k < n:
        v = row[k]
        if v in (2, 3, 8, 9):
            e = k
            while e+1 < n and row[e+1] == v: e += 1
            runs[(int(v), k, e)] = 1; k = e+1
        else: k += 1
    nxt = {}
    for key in runs:
        nxt[key] = openr.pop(key) if key in openr else j
    for (v, k0, k1), j0 in openr.items(): TILES.append([v, round(k0*G-E, 2), round((k1+1)*G-E, 2), round(j0*G-E, 2), round(j*G-E, 2)])
    openr = nxt
for (v, k0, k1), j0 in openr.items(): TILES.append([v, round(k0*G-E, 2), round((k1+1)*G-E, 2), round(j0*G-E, 2), round(n*G-E, 2)])
json.dump({'bearing': round(B, 2), 'ext': E, 'tiles': TILES, 'plots': PLOTS, 'bldg': BLDG, 'parks': PARKS, 'trees': TREES,
           'roads': ROADS, 'near': [NX0, NX1, FAR, GATE]}, open(out, 'w'))
print('tiles', len(TILES), 'trees', len(TREES))
