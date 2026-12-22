"""Builds the online version: a small page, and the house in separate files that load in the order they are needed.

Usage: python3 build_web.py <packed> <packed_extras.json> <three.bundle.js> <packed_web> <output folder>
(build_web.sh calls it with the right paths.)

What the street view needs comes first, with small light maps and textures. The rooms behind it and the sharp pictures
follow while the house is already on screen (src/furnish.js). Every file has its own fingerprint in its name, so
browsers can keep it for good and still get a new one after a change.
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import zlib

from build import HERE, fill, heads, poster, poster_file, read, rounded, style, viewer_code

# rooms you can see from the street; their small things are left out of that view too, except on the balcony
SEEN = {'ext', 'fbal', 'bed1', 'kitchen', 'living', 'dress1', 'stairs', 'stairs_cp', 'lift'}
SMALL_THINGS_LATER = {'living', 'dress1'}
INSIDE_GROUND = {'gdrg', 'groom', 'gbath', 'gwc'}


def group_size(group):
    """Bytes of one packed mesh (the layout is in src/geometry.js)."""
    _, kind, points, corners = group[:4]
    extra = 4 if kind == 'lm' else 6 if kind[0] == 'v' else 0
    return corners * 3 + points * (15 + extra)


def needed_first(model, head, group):
    room, kind = group[:2]
    if room in head.get('mv', {}):
        return True  # doors and drawers: tiny, and much depends on them
    if model == 's_geo':
        return room not in INSIDE_GROUND
    small_thing = kind[0] == 'v' and room in SMALL_THINGS_LATER
    return room in SEEN and not small_thing


def split_model(model, head, data):
    """Two packed models and their tables: what the first view needs, and the rest."""
    raw, parts = zlib.decompress(data), []
    for wanted in (True, False):
        groups, chunks, at = [], [], 0
        for g in head['groups']:
            if needed_first(model, head, g) == wanted:
                size = group_size(g)
                chunks.append(raw[g[4]:g[4] + size])
                groups.append([*g[:4], at, *g[5:]])
                at += size
        parts.append((groups, zlib.compress(b''.join(chunks), 9)))
    (head['groups'], first), (head['later'], later) = parts
    return first, later


def smaller(code, kind='js'):
    """A script or stylesheet without comments and spaces. Needs Node; without it the page still works, just a little larger."""
    try:
        return subprocess.run(['npx', '--yes', 'esbuild@0.28.2', f'--loader={kind}', '--minify', '--target=es2022', '--legal-comments=inline'],
                              input=code, capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError) as e:
        print('Could not shorten the script, using it as it is:', getattr(e, 'stderr', e))
        return code


def main():
    packed, extras, three, web, out = sys.argv[1:6]
    shutil.rmtree(f'{out}/d', ignore_errors=True)
    os.makedirs(f'{out}/d')

    def put(name, ext, data):
        path = f'd/{name}.{hashlib.sha256(data).hexdigest()[:8]}{ext}'
        with open(f'{out}/{path}', 'wb') as f:
            f.write(data)
        return path

    files, first = {}, set()

    def add(name, ext, data, now):
        files[name] = [put(name, ext, data), len(data), int(now)]

    tables = heads(packed, extras)
    for model, table in (('geo', 'head'), ('s_geo', 's_head'), ('t_geo', 't_head')):
        now, later = split_model(model, tables[table], read(f'{packed}/{model}.bin', 'rb'))
        add(model, '.bin', now, True)
        add(f'{model}_later', '.bin', later, False)
    for name, table in tables.items():
        add(name, '.json', json.dumps(rounded(table), separators=(',', ':')).encode(), True)
    small = {os.path.splitext(f)[0] for f in os.listdir(web)}
    for folder in (packed, web):
        for name, ext in (os.path.splitext(f) for f in sorted(os.listdir(folder))):
            if ext not in ('.webp', '.bin') or name in files:
                continue
            now = f'{name}_s' not in small and not name.endswith('_m') and not name.startswith(('pano_', 'night_', 't_scr'))
            add(name, ext, read(f'{folder}/{name}{ext}', 'rb'), now)

    app = put('app', '.js', smaller(read(three) + '\n' + viewer_code()).encode())
    loader = smaller(read(f'{HERE}/web.js').replace('FILE_LIST', json.dumps(files, separators=(',', ':'))))
    page = fill(
        read(f'{HERE}/page.html'),
        HEAD=f'<script defer fetchpriority="high" src="{app}"></script>\n<script>{loader}</script>',
        META=read(f'{HERE}/meta.html').strip(),
        FAVICON=read(f'{HERE}/favicon.html'),
        STYLE=f'<style>{smaller(style(), "css")}</style>',
        ICONS=read(f'{HERE}/icons.svg').replace('\n', ''),
        POSTER=poster(lambda name: put(f'poster_{name}', '.webp', poster_file(name))),
        DATA='',
        SCRIPTS='',
    )
    with open(f'{out}/index.html', 'w') as f:
        f.write(page)
    keep = [{'key': 'Cache-Control', 'value': 'public, max-age=31536000, immutable'}]
    every = [{'key': 'X-Content-Type-Options', 'value': 'nosniff'},
             {'key': 'Referrer-Policy', 'value': 'strict-origin-when-cross-origin'},
             {'key': 'X-Robots-Tag', 'value': 'noindex'}]
    # the picture shown when the link is shared: a fixed name, because meta.html gives its full address
    shutil.copy(f'{HERE}/poster/preview.jpg', f'{out}/preview.jpg')
    with open(f'{out}/vercel.json', 'w') as f:
        json.dump({'headers': [{'source': '/(.*)', 'headers': every}, {'source': '/d/(.*)', 'headers': keep}]}, f, indent=2)
    now = sum(size for _, size, is_first in files.values() if is_first)
    print(f'{out}: {len(files) + 3} files. Before the house appears {now / 1e6:.1f} MB, '
          f'in all {sum(f[1] for f in files.values()) / 1e6:.1f} MB')


if __name__ == '__main__':
    main()
