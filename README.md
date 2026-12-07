# Home Tour 3D: House Of Daksh Batra

A five-level family house, turned from 2D floor plans into a 3D walkthrough you can open in a browser: walk through every room, open doors and drawers, ride the lift, watch the sun move through the day, and see each floor as a dollhouse. Built with Claude Code, Blender and Three.js.

**Open it:** https://dakshbatra.github.io/home-tour-3d/

**Second version, with an open plan 4th floor:** https://dakshbatra.github.io/home-tour-3d/open-plan/ (the same house, but the 4th floor has no Bedroom-1 and no wall between the living room and the theatre: one big area with a lounge, a breakfast bar and a curtain that can close the theatre off). See [The open plan version](#the-open-plan-version-of-the-4th-floor) below.

It is one 29 MB file, so give it a moment on a phone. You can also download `index.html` and double-click it: it works offline, with no server and no installation.

| Path | What it is |
|---|---|
| `index.html` | The whole walkthrough in one file (main version) |
| `open-plan/index.html` | The same, with the open plan 4th floor (32 MB). Its source is on the `open-plan` branch |
| `renders/` | Stills of every room, walkthrough screenshots, and the 4th floor drawings (main and open plan) |
| `renders/3d-source/` | Blender models and Python scripts, the viewer source, and the test scripts |
| `AI-3D-Ghar-Guide.pdf` | A step-by-step guide (in Hinglish) to making one of these yourself |

The notes below were written for the family while the house was being modelled.

---

## The walkthrough

`index.html` is the whole building as one file (29 MB): the street, the ground floor from your ground floor drawing (3 cars inside, the Crysta outside, the EV charger, the inverter and meters, a drawing room, a bedroom and two toilets), and four homes. Everything (the 3D engine, the model, the light, the textures) is inside it. It needs no internet, no server and no installation.

| Floor | Home of |
|---|---|
| 4th | Deepika Chachi (home theatre in place of Bedroom-2, the store and the washing area) |
| 3rd | Yuvi Batra |
| 2nd | Jai Batra |
| 1st | Daksh Batra |
| Ground | Parking with Mahindra XEV 9e (white), Mahindra XUV700 (white) and Innova Hycross (white) inside, Innova Crysta (maroon) parked outside the gate, the EV charger, the inverter and meters, a drawing room, a bedroom with its toilet, an outer toilet and the rear setback |

## How it starts

1. The camera starts far away over the neighbourhood and flies up to the building. **Skip** goes straight to the building.
2. **Choose a floor:** click a floor on the building or in the list. On a keyboard, press 1 to 4, or G or 0 for the ground floor.
3. That floor slides out of the building and opens as a dollhouse with its owner's name.
4. **Walk in**, take the **Guided tour**, or click a room name to land in that room. **Back to the building** plays it in reverse.

## How to open it

**Laptop:** double-click `index.html`. Use a current Chrome, Edge, Safari or Firefox.

**Phone:** send yourself the file and open it in Chrome (Android) or Safari (iPhone). Some phones only preview an HTML file inside WhatsApp, Mail or Files. If buttons do not work there, choose "Open in browser". If your phone refuses, open it on a laptop.

**Picture quality on a phone** is the same as on a laptop: the same sharpness, textures, shadows and reflections. It needs about 620 MB of graphics memory, which current phones have. If the browser reloads the page because the phone ran short of memory, it opens again in a lighter mode, and a message says so. To always use the lighter mode, add `?low` to the end of the address.

| | Laptop | Phone |
|---|---|---|
| Walk | W A S D or arrow keys, Shift to go faster | Push the round pad at the bottom left: up walks forward, down steps back, left and right turn. Push a little to go slowly, all the way to walk. The **Step** buttons move sideways and **Run** goes faster |
| Look | Click once and move the mouse (Esc frees it), or drag | Drag anywhere: the view turns the way your finger moves (drag right to turn right, down to look down). You can walk with one thumb and look with the other |
| Open a door, gate, drawer or wardrobe | Click it, or look at it and press E | Tap it |
| Choose another floor | **Building** button, or **Floors** to take the lift | the same |
| Hide the buttons | H | Views → Hide buttons |
| Save a picture | P, or Views → Save picture | Views → Save picture |

## What is built

- **Four homes** from the First Floor (Opt.-2) drawing, with walls, doors, windows and room sizes to scale, furnished to match your renders. The 1st, 2nd and 3rd floors are the same.
- **4th floor home theatre:** the 4th floor has no store and no washing area. Bedroom-2, the store and the washing area are one theatre, 24'4½" × 16'0", that runs to the outer wall, and Dressing room 2 is its snack bar (7'0" × 7'6"). A 150" screen sits on the outer wall, and 11 recliners face it in three rows (4 on the floor, 4 on a 6½" step, 3 on a second step 1'1" up). There are tower, centre and rear speakers, a projector, a star ceiling, dark acoustic wall panels and blackout curtains at the balcony door. The snack bar has a glass drinks fridge, popcorn and coffee machines. A new wall closes the old washing area off from the rear balcony. Toilet 2 and the master bedroom are unchanged. The rear balcony door still opens.
- **Ground floor, from your ground floor drawing:** a 9'3" front setback behind the boundary wall, with a lit "House Of Daksh Batra" name on the solid part of the wall. There are three gates, all opening inwards: a 6' walk-in gate, a 9'4½" double car gate between two lamp pillars, and a 6' side gate.
- **Cars:** the parking (22'7" × 45'0") holds three cars where the drawing shows them, nose-in towards the rooms: the XEV 9e at the back on the left, next to the EV charger on the left side wall; the Hycross in the middle; and the XUV700 in front on the left. The Crysta is parked on the street, along the kerb outside the gate.
- **Inverter and meters** in the small bay in front of the lift (the drawing's second parking spot, 8'9" × 14'7"), where the bicycles were: a steel rack with 4 tall tubular batteries and the inverter on top, a distribution board above it, and a meter cabinet on the lift's front wall with 5 meters, one for each home and one for the lift and common lights. There is no generator.
- **Drawing room** (12'0" × 16'0") and **bedroom** (11'7½" × 16'0") behind the parking, each with a door from the parking and a slider to the rear setback. The bedroom has its own toilet (7'0" × 9'0"). The **outer toilet** (7'0" × 4'7½") opens from the rear setback.
- **Rear setback:** a paved open court behind the rooms with 7' walls, wall lights, a planter and a bench.
- **Outside:** the full front of the building with the real rooms visible behind the glass, the street, a park and neighbouring houses.
- **Walls and furniture stop you.** All six room doors, both shower doors, both balcony sliders, the lift doors, wardrobes, kitchen units, drawers and the washing machines open. On the ground floor the four room doors, both sliders and all three gates open.
- **Minimap** with "you are here", room name labels with sizes, and a **Rooms** menu to jump to any room.
- **Tour**: 15 stops in a home (12 on the 4th floor), 14 stops on the ground floor. It ends in the dollhouse.
- **Dollhouse**: the floor from above with the roof off. Drag to turn it, scroll or pinch to zoom, click a name to go there.
- **Floors**: the lift goes to all five levels, and the stairs run from the parking to the 4th floor. The street drops lower as you go up.
- **Light**: the real sun for Rohtak (28.90° N, 76.61° E) for any date and time, moving sunlight and shadows through the windows, and lamps that come on in the evening. "Play the day" runs a whole day.
- **Views**: 38 saved views, each from the same camera position as the still of the same name (for example `kitchen_1` matches `renders/full_house/kitchen_1.jpg`). Number 1 of each room is the main one. The Bedroom-2 and Dressing room 2 views open on the 3rd floor, because the 4th floor has the theatre there. The other 4 of your 42 stills (`full_floor_*`) are pictures of the whole floor from above: use the Dollhouse for those.

## Room sizes used

| Room | Built | Note |
|---|---|---|
| Living + dining | 23'0" × 16'0" | no window on the plan |
| Kitchen | 11'3" × 13'4" | open to the living room |
| Wet kitchen | 11'3" × 6'0" | window 7'3" |
| Bedroom-1 (master) | 13'2" × 19'0" | 10'5" slider to the front balcony |
| Dressing room 1 | 7'0" × 6'10" | window 3'1" |
| Toilet 1 | 7'0" × 8'0" | no window on the plan |
| Stairs and lobby | 8'0" × 14'7½" | 8 treads of 10½" per flight |
| Lift | 6'3" × 5'7" | |
| Bedroom-2 | 16'0" × 16'0" | 11'3" slider to the rear balcony |
| Dressing room 2 | 7'0" × 7'6" | no window on the plan |
| Toilet 2 | 7'0" × 9'9" | label says 9'6", the walls are drawn 9'9" |
| Store | 8'0" × 10'0" | not on the 4th floor |
| Washing | 8'0" × 9'0" label | 8' × 6' walled, 9' only with the balcony strip; not on the 4th floor |
| Front balcony (west) | 32'10" × 5'0" | |
| Rear balcony (east) | about 24'9" × 3'3" | no size on the plan, measured from the drawing |

Doors: main 3'9", both bedrooms 3'6", store 3'3", toilets 2'9", showers and lift 2'6". Dressing openings 3'4" and 2'9" have no door.

## Your answers, as built

1. Bedroom-1 faces west, Bedroom-2 faces east.
2. Slab 11 ft, false ceiling 9 ft, doors 7 ft.
3. The round lift in the dining area is gone. The main lift by the stairs stays.
4. The drawing is the first floor. The 2nd and 3rd floors are identical. The 4th floor has the home theatre.
5. The Bedroom-2 door and the store doorway are kept as drawn.
6. The look comes from the images in `renders/full_house`.
7. Title: House Of Daksh Batra. The plot number and phone number are not in the file.
8. Owners: 1st Daksh Batra, 2nd Jai Batra, 3rd Yuvi Batra, 4th Deepika Chachi.
9. The ground floor follows your ground floor drawing. "Mahindra 700" is the XUV700. The XEV 9e, Hycross and XUV700 park inside. The Crysta parks outside.
10. Car colours: XEV 9e white, XUV700 white, Innova Hycross white, Innova Crysta maroon.
11. 4th floor: no Bedroom-2, no store and no washing area. They are one theatre room out to the outer wall, with 11 recliners. Toilet 2 stays.
12. The ground floor has the drawing's rear setback instead of a balcony. Floors 1 to 4 keep their rear balcony.
13. The ramp, the guest bedroom and the seating corner of the earlier version are gone. The rooms are the ones on your drawing.
14. No generator. The inverter, its batteries and the meters stand where the bicycles were, in front of the lift. The EV charger is on the left side wall, and the XEV 9e parks next to it.

## Assumptions (please correct any that are wrong)

**Heights, which the plan does not give**
1. The raised middle of each tray ceiling is at 9'9". The border is at 9'0".
2. Slab thickness 7", so floor to floor is 11'7", climbed in 18 equal risers of about 7¾".
3. Both balcony sliders are 8'2" high.
4. Wet kitchen window: sill 3'4", head 7'7".
5. Dressing room 1 window: sill 3'0", head 7'6".
6. Toilet 2 window: sill 5'0", head 7'7".
7. The two dressing-room openings are 8'2" high.
8. Your eye height is 5'3".

**Where the drawing can be read in more than one way**

9. The narrow strip between the two stair flights is an open well.
10. The thick line in each shower is a seat ledge.
11. The TV is on the wall beside the main door. The plan does not mark a TV wall.
12. The tall fridge unit stands in the drawn right-hand kitchen counter. The plan does not mark a fridge.

**Furniture and finishes**

13. The plan only sketches furniture, so the dining table, sofas, beds and washers are real-life sizes placed where they are drawn.
14. A plant stands where the round dining lift was.
15. The lift cabin inside (panels, mirror, buttons) is my design.
16. Door stops, thresholds and the lift sill are standard details.
17. Plants, books, bags, clothes and pictures are styling.

**Ground floor (the layout is from your drawing; heights, furniture and finishes are my design)**

18. Floor to ceiling 10'7", beams at 9'9". The stairs and lift continue straight down from the first floor. Column positions follow the walls above. They are **not** a structural design.
19. Cars: the drawing shows three car outlines but not which car is which. The XEV 9e is at the back left beside the charger, as you asked. I put the Hycross in the middle and the XUV700 in front. The plates show the model names, not your numbers.
20. The front setback falls 7" from the parking to the gate, and the apron outside falls another 9" to the footpath.
21. The gates are black steel frames with wooden slats, like the house doors. The two car gate leaves open one at a time or together.
22. Drawing room: tray ceiling with a chandelier, three sofas, TV wall, AC and curtains. Bedroom: bed, TV wall, AC, fan and a 4-door wardrobe along the front wall. The wardrobe is not on the drawing.
23. Rear setback: about 6' deep and open to the sky, with planting and a bench.
24. The lobby door, name board and planting are styling. The charger is about halfway along the left wall. The sizes of the inverter, the 4 batteries and the 5 meters are typical, not calculated.

**Outside**

25. The front of the building (wood slats, lamps, railings, terrace pergola, water tanks, solar panels) is my design around your real balconies and windows.
26. The street, park, trees and neighbouring houses are invented. They are not your real neighbours.
27. The view heights assume 11'7" per floor.
28. The terrace is only seen from outside. The stairs stop below it with a message.

## Check with your architect

- Store and washing can only be reached through Bedroom-2 (1st to 3rd floors).
- The Bedroom-2 door, fully open, stands across the first 11" of the store doorway.
- Ground floor: the car gate is 9'4½" between the pillars. That is enough for one car at a time, but the XEV 9e at the back left needs room to turn in past the XUV700. Check the turning space.
- 4th floor: the theatre removes the wall between Bedroom-2 and Dressing room 2 up to the toilet, and the walls of the store and the washing area. Check none of them is load-bearing. The new wall between the old washing area and the rear balcony stands on the slab, so check the slab can carry it.
- The battery rack needs some ventilation, and the EV charger needs its own circuit from the meter board. Ask an electrician about the inverter and battery sizes.
- The front setback slope and the kerb cut must follow your municipality's rules.
- The living room, Toilet 1 and Dressing room 2 have no window. Toilet 1 needs a duct or exhaust.
- Toilet 2 label (9'6") and drawn length (9'9") do not agree.
- Washing label (9'0") and walled length (6'0") do not agree (1st to 3rd floors).

## What is still open

**Needs your answer**
- The assumed heights above (window sills, sliders, tray ceiling). Give me the real numbers and I will change them.
- The TV wall and the fridge position, because the plan marks neither.
- Whether the Hycross (middle) and the XUV700 (front left) are in the right spots.

**Not done**
- The terrace cannot be walked on.
- The 1st, 2nd and 3rd floor homes have the same furniture. Tell me if a floor should look different.
- The 42 stills were not rendered again. They show one floor, without the new street, the parking or the theatre.
- This version was tested on this Mac in Chromium at phone, tablet and laptop sizes, and in Safari on an iPhone simulator (iPhone 18 Pro Max, held upright and sideways). It was not tested on a physical phone, on Android, in Firefox or on Windows.

**Test results** (after making the 4th floor theatre bigger)
- The walk pad, at three screen sizes (two phones upright, one sideways): forward, back, turning on the spot, walking in a curve, a small push walks slowly, stopping on release, both Step buttons, Run, and walking with one thumb while looking with the other. Dragging the picture turns the same way as the finger moves (right turns right, down looks down). The pad hides in the dollhouse and the tour.
- No button or message covers another at 11 screen sizes, from a small phone held sideways to a laptop.
- 29 of 29 checks with real clicks and keys: opening, picker, every panel, lift, gates, walking out of the gate to the street, tour, dollhouse.
- 34 of 34 checks of the layout: the theatre on the 4th floor, with no store, washing area or store door there, open floor where their walls were, the new wall to the rear balcony and the two steps under the back rows (and Bedroom-2, the store and the washing area still on the 3rd), every ground floor stop including the inverter and meters, the four room doors, both sliders and all three gates picked from where you would stand, walking through the door into the drawing room, and the Crysta outside with three cars inside.
- Walking in the theatre: you step up onto the first step between the rows, the recliners and walls stop you, and the side aisle from the door to the snack bar is clear.
- Scripted visitors: 135 actions on a laptop-size screen and 141 on a phone-size screen (walking with the pad), across all five levels, the ground floor rooms, the rear setback and the street, with no errors and nobody stuck.
- Tours: 14 stops on the ground floor, 12 on the 4th floor, 15 on the others, each ending in the dollhouse.
- Stairs walked from the 4th floor down to the parking and out through the small gate to the footpath. The lift reached all five levels.
- The dollhouse fits, with no overlapping names, at 19 screen sizes from a phone held sideways to a wide monitor.
- 60 pictures a second in every part on this Mac, the new theatre included, at laptop size and at phone size with full phone quality. A real phone or an older laptop will be slower, and the page lowers its sharpness by itself to stay smooth.
- From the previous round of tests (not repeated for the bigger theatre): at iPhone Pro Max size in Chromium, full phone quality used about 620 MB of graphics memory after visiting three floors (the lighter mode about 350 MB). On the iPhone simulator the full-quality page opened and walked with the pad. The simulator runs on this Mac's graphics chip, so a real phone's speed and memory are still untested.
- Opening the page again after a simulated out-of-memory reload switched to the lighter mode and showed the message. A normal reload stayed at full quality.
- The page makes no internet requests.

**Looks different from the stills**
- The cars are modelled from scratch to their real length, width and wheelbase. They are recognisable, but they are not the makers' own 3D models, and the small details are simplified. You cannot open them or see inside.
- The view from the windows and balconies is now the new street, so it differs from the stills.
- A browser draws about 60 pictures a second, and each still took minutes. So reflections are simpler, sun patches are softer, and small fabric detail is less sharp.
- Balcony glass seen from outside shows the room but does not mirror the street.
- Very close up you may see faint stripes on the bed throws, tiny dark dots at the foot of the ribbed mirror panels, and a dotted joint line on the living room TV panel.
- The mirrors show the room but not you.
- The two Bedroom-2 bedside pendants hang from a brass ceiling plate in the stills. In the walkthrough they still hang from a lit ceiling spot.

## The 42 stills

- `renders/walkthrough_previews/`: 21 pictures taken in the walkthrough. 18 to 21 are the open plan version of the 4th floor. The others: the building at dusk, the theatre, and 12 of the new ground floor (the Crysta outside, the front setback, the three cars, the inverter and meters, the drawing room, the bedroom, both toilets, the rear setback and the dollhouse). `ground_floor_overview.jpg` puts 12 ground floor views on one page.
- `renders/drawings/4th_floor_home_theatre.pdf`: the 2D drawing of the 4th floor, made from the first floor drawing. Sheet 1 is the whole floor with the theatre (no store or washing area), snack bar and theatre electrical points. Sheet 2 is the theatre on its own at a larger size, with a section through the three rows of seats. The PNGs are pictures of the two sheets.
- `renders/full_house/` has the 42 stills from the corrected model: 9 ft false ceiling, no round dining lift, 2560 × 1440.

## The open plan version of the 4th floor

`open-plan/index.html` (online at https://dakshbatra.github.io/home-tour-3d/open-plan/) is the whole walkthrough again. Floors 1 to 3 and the ground floor are the same as the main version; only the 4th floor differs.

On the 4th floor there is no Bedroom-1 and no wall between the living room and the theatre. The kitchen, living and dining, lounge and theatre are one big area. Bedroom-1 is a **lounge** (13'2" × 19'0") with two sofas, two armchairs, a round marble coffee table, side tables, a floor lamp and a rug, open to the living room and to the front balcony slider. The wall between the kitchen and Bedroom-1 is gone too: the kitchen's right-hand counter is a **peninsula** with walnut flutes on its back and a marble **breakfast bar** with three stools on the lounge side. Dressing room 1 is the way from the lounge to Toilet 1. Where the wall between the living room and the theatre stood, a **blackout curtain** on a ceiling track under a walnut pelmet can close the theatre off. It is shown open, drawn back to both ends. One onyx floor runs from the kitchen through the lounge and the living room to the theatre carpet.

Everything else on the 4th floor is as in the main version: the theatre with 11 recliners, the snack bar, Toilet 2 and the rear balcony. In the walkthrough the lounge is a stop in the guided tour and a name in the dollhouse, and the Rooms menu has it on the 4th floor.

**Assumptions in this version**

- The 4th floor living room has no TV. Its TV wall and the panelled wall behind the sofa stood on the walls that are gone, so a low walnut console with a few objects stands where the TV was. Tell me if you want a TV, for example on a stand or in the lounge.
- The lounge furniture, the breakfast bar and its three stools are my design.
- The kitchen's upper cupboards and microwave on the removed wall are gone, and the peninsula has a low 6" splash. The tall unit at its end stays and goes up to the ceiling.
- The theatre curtain is shown open and cannot be closed in the walkthrough.
- The false ceiling runs flush across where the removed walls were.

**Check with your architect:** the walls of Bedroom-1 (to the kitchen and to the living room) and the wall between the living room and the theatre are removed. Check none of them is load-bearing, and whether a beam will show where they were.

**Drawing:** `renders/drawings/4th_floor_open_plan.pdf`, with pictures of its two sheets (`4th_floor_open_plan_sheet1.png`, `4th_floor_open_plan_theatre_sheet2.png`). **Pictures from the walkthrough:** `renders/walkthrough_previews/18_*` to `21_*`.

**Tests of this version:** 45 of 45 layout checks (the open plan, the lounge, walking where the walls were, clicking "Lounge" in the dollhouse, and Bedroom-1 with its walls back on the 3rd floor), the 29 click-and-key checks, all tours (12 stops on the 4th floor, the lounge included), the stairs and lift, the dollhouse and menu fits, the walk pad at three sizes, scripted visitors on laptop and phone, and 60 pictures a second on the open plan at laptop and phone size. Its sharper 4th floor light needs about 60 MB more graphics memory on a phone than the main version.

**Source:** the `open-plan` branch of this repository. `theatre/open4.py` builds the lounge, the peninsula, the console and the curtain, and the viewer swaps in the 4th floor kitchen, living room and lounge.

## Source

You do not need any of these to use `index.html`.

- `renders/3d-source/walkthrough/`: the model, the light baking and the viewer code of the walkthrough. `site/` is the ground floor, cars and street (`rooms.py` the drawing room, bedroom and toilets, `front.py` the setback and gates). `drawings/` makes the 4th floor drawing. `theatre/` is the 4th floor theatre.
- `renders/3d-source/full_house_9ft/`: the Blender model and scripts of the new stills.
