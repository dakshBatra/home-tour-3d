"""Makes the smaller pictures for the online version from packed/ into packed_web/. Needs Pillow. Run it after packing.

_s: half size, for the first view and for weak devices.   _m: full size, lightly compressed, for phones.
"""
import os

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
PICTURES = ['tile0', 'tile1', 'tile2', 'tile3', 'tile4', 'tile5', 'pics']
LIGHT = ['lmA', 'lmB', 't_lmA', 't_lmB', 's_lmA', 's_lmB']
FOR_PHONES = ['lmA', 'lmB']  # the other light maps are already lightly compressed


def make(name, ending, half, quality, shrink=Image.BOX):
    picture = Image.open(f'{HERE}/packed/{name}.webp').convert('RGB')
    if half:
        picture = picture.resize((picture.width // 2, picture.height // 2), shrink)
    target = f'{HERE}/packed_web/{name}{ending}.webp'
    picture.save(target, 'WEBP', quality=quality, method=6)
    print(os.path.basename(target), picture.size, round(os.path.getsize(target) / 1e6, 2), 'MB', flush=True)


os.makedirs(f'{HERE}/packed_web', exist_ok=True)
for name in PICTURES:
    make(name, '_s', True, 84, Image.LANCZOS)
for name in LIGHT:
    make(name, '_s', True, 94)
for name in FOR_PHONES:
    make(name, '_m', False, 96)
