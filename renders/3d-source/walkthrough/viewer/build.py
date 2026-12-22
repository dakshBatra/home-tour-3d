"""Joins the viewer, three.js and the packed house into one index.html that works without internet.

Usage: python3 build.py <packed folder> <packed_extras.json> <three.bundle.js> <output.html>
(build.sh calls it with the right paths.)
"""
import base64
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# The source files share one scope, as if they were a single script. A file may use functions from any other file,
# but a table or value has to come after the ones it is made from, so the order matters.
SOURCES = """
    core download rooms decode shaders programs geometry place scene sun reflections
    state walking floors visibility doors daylight views camera loop lift
    building building-draw building-camera picker dive ground-floor
    messages minimap route tour dollhouse menus input furnish start
""".split()


def read(path, mode='r'):
    with open(path, mode) as f:
        return f.read()


def rounded(value):
    """Five decimals are plenty for feet; it keeps the page smaller."""
    if isinstance(value, float):
        return round(value, 5)
    if isinstance(value, list):
        return [rounded(v) for v in value]
    if isinstance(value, dict):
        return {k: rounded(v) for k, v in value.items()}
    return value


def data_block(name, text):
    return f'<script type="text/plain" id="d-{name}">{text}</script>'


def json_block(name, value):
    return data_block(name, json.dumps(rounded(value), separators=(',', ':')).replace('</', '<\\/'))


def heads(packed, extras_file):
    """The three tables of contents: the floors (with the walls you cannot walk through), the outside, the 4th floor."""
    found = {k: json.loads(read(f'{packed}/{k}.json')) for k in ('head', 's_head', 't_head')}
    extras = json.loads(read(extras_file))
    found['head'].update(caps=extras['caps'], walls=extras['walls'])
    return found


def viewer_code():
    app = '\n'.join(read(f'{HERE}/src/{name}.js') for name in SOURCES)
    return f'(()=>{{"use strict";\n{app}\n}})();'


STYLES = ('tokens', 'parts', 'screens', 'motion')  # later files may override earlier ones


def style():
    return '\n'.join(read(f'{HERE}/style/{name}.css') for name in STYLES)


def fill(page, **parts):
    """Puts each part in place of its <!--NAME--> mark in page.html."""
    for name, content in parts.items():
        assert f'<!--{name}-->' in page, f'<!--{name}--> is missing from page.html'
        page = page.replace(f'<!--{name}-->', content)
    return page


def poster(address):
    """The loading picture: the first frame of the opening flight, so the live house takes over without a jump.
    The camera only depends on whether the screen is upright, and the picture is cropped at the sides, like the 3D view."""
    return (f'<picture><source media="(orientation:portrait)" srcset="{address("tall")}">'
            f'<img src="{address("wide")}" alt="" fetchpriority="high"></picture>')


def poster_file(name):
    return read(f'{HERE}/poster/{name}.webp', 'rb')


def house_data(packed, extras_file):
    """Every packed file as a text block. After each block, DL() tells the loading screen how much has arrived."""
    blocks = [json_block(name, head) for name, head in heads(packed, extras_file).items()]
    for name, ext in (os.path.splitext(f) for f in sorted(os.listdir(packed))):
        if ext in ('.webp', '.bin'):
            blocks.append(data_block(name, base64.b64encode(read(f'{packed}/{name}{ext}', 'rb')).decode()))
    total, done, out = sum(map(len, blocks)), 0, []
    for block in blocks:
        done += len(block)
        out += [block, f'<script>DL({done / total:.3f})</script>']
    return '\n'.join(out)


def main():
    packed, extras, three, target = sys.argv[1:5]
    scripts = [read(three).replace('</script', '<\\/script'), viewer_code()]
    page = fill(
        read(f'{HERE}/page.html'),
        HEAD='',
        META=read(f'{HERE}/meta.html'),
        FAVICON=read(f'{HERE}/favicon.html'),
        STYLE=f'<style>\n{style()}</style>',
        ICONS=read(f'{HERE}/icons.svg'),
        POSTER=poster(lambda name: 'data:image/webp;base64,' + base64.b64encode(poster_file(name)).decode()),
        DATA=house_data(packed, extras),
        SCRIPTS='\n'.join(f'<script>{code}</script>' for code in scripts),
    )
    with open(target, 'w') as f:
        f.write(page)
    print(target, round(len(page) / 1e6, 1), 'MB')


if __name__ == '__main__':
    main()
