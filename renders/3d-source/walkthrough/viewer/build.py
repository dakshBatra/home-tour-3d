"""Joins the viewer, three.js and the packed house into one index.html that works without internet.

Usage: python3 build.py <packed folder> <packed_extras.json> <three.module.min.js> <output.html>
(build.sh calls it with the right paths.)
"""
import base64
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# The source files share one scope, as if they were a single script. A file may use functions from any other file,
# but a table or value has to come after the ones it is made from, so the order matters.
SOURCES = """
    core rooms decode shaders geometry scene sun reflections
    state walking floors visibility doors daylight views camera loop lift
    building building-draw building-camera picker dive ground-floor
    messages minimap route tour dollhouse menus input start
""".split()


def read(path, mode='r'):
    with open(path, mode) as f:
        return f.read()


def three_as_script(path):
    """three.js ships as a module, which a page opened from disk cannot load. Wrap it so it becomes the global THREE."""
    code = read(path)
    start = code.rindex('export{')
    names = [n.split(' as ') if ' as ' in n else [n, n] for n in code[start + 7:code.rindex('}')].split(',')]
    exports = ','.join(f'{public.strip()}:{private.strip()}' for private, public in names)
    script = 'var THREE=(()=>{' + code[:start] + ';return{' + exports + '}})();'
    assert 'import.meta' not in script and not re.search(r'\bimport\s*[{*"\']', script)
    return script.replace('</script', '<\\/script')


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


def house_data(packed, extras_file):
    """Every packed file as a text block. After each block, DL() tells the loading screen how much has arrived."""
    head, extras = json.loads(read(f'{packed}/head.json')), json.loads(read(extras_file))
    head.update(caps=extras['caps'], walls=extras['walls'])
    blocks = [json_block('head', head)]
    blocks += [json_block(k, json.loads(read(f'{packed}/{k}.json'))) for k in ('s_head', 't_head')]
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
    app = '\n'.join(read(f'{HERE}/src/{name}.js') for name in SOURCES)
    page = read(f'{HERE}/shell.html')
    for mark, content in (('<!--DATA-->', house_data(packed, extras)), ('/*THREE*/', three_as_script(three)), ('/*APP*/', app)):
        assert mark in page, f'{mark} is missing from shell.html'
        page = page.replace(mark, content)
    with open(target, 'w') as f:
        f.write(page)
    print(target, round(len(page) / 1e6, 1), 'MB')


if __name__ == '__main__':
    main()
