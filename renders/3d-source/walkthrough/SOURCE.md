# Walkthrough source

| Folder | What it is |
|---|---|
| `viewer/` | Page, camera, walking, doors, light and menus (JavaScript). |
| `packed/`, `packed_extras.json` | The model, baked light and textures, ready for the viewer. |
| `three.module.min.js` | Three.js r170, MIT licence. |
| `model/` | Blender 5.3 scripts for the rooms, the light bake and the packer. |
| `site/` | Blender scripts for the ground floor (rooms in `rooms.py`, setback and gates in `front.py`), the four cars, the front of the building and the street, with their own bake (`fullbake.sh 320 512`) and packer (`spack.py`). `span.py` and `pconv.py` render the street views seen from the balconies. |
| `theatre/` | Blender scripts for the 4th floor: the theatre and the open plan around it. Model (`tmodel.py` builds the floor from the first floor scripts, `theatre.py` the theatre, `open4.py` the lounge, the kitchen peninsula, the console and the theatre curtain), bake (`tfull.sh`, with a second pass for the inside of the cupboards) and packer (`tpack.py`, which writes the `t_*` files in `packed/`). The viewer swaps in the 4th floor kitchen, living room and lounge (`use4` in `viewer/app.js`). |
| `tests/` | The Playwright scripts. `uitest.mjs` is the main check, then `redesign.mjs` (theatre, ground floor rooms, doors, gates and cars), `stairs.mjs`, `tour.mjs 0`, `tour.mjs 4`, `walk.mjs laptop 100` and `fps.mjs`. Set `PAGE=` to the page to test. |

- **Change the viewer only:** edit `viewer/`, then run `./build.sh`. It writes a new `index.html` inside this folder and never touches the one in the project folder.
- **Change the parking or street:** edit `site/`, set `S=` in its scripts, bake, pack, then `./build.sh`.
- **Change the rooms:** edit `model/`, set the work folder path (`S=`) at the top of the scripts, then run `rb.sh` (bake, about 30 minutes on this Mac) and `mk.sh`. The bake needs about 5 GB of free space. The raw bake is not stored here.
