# Home Tour 3D: House Of Daksh Batra

A five-level family house, turned from 2D floor plans into a 3D walkthrough you can open in a browser: walk through every room, open doors and drawers, ride the lift, watch the sun move through the day, and see each floor as a dollhouse. Built with Claude Code, Blender and Three.js.

**Open it online:** https://house-of-daksh-batra.vercel.app or https://dakshbatra.github.io/home-tour-3d/

The 4th floor has a living room where 20 people can sit, next to a home theatre with 11 recliners behind its own wall.

The Vercel address sends the house in parts: the building appears after about 7 MB, and the rooms and the sharp pictures follow while you look around. The GitHub address and `index.html` are the whole house in one 32 MB file, so give that a moment on a phone. You can also download `index.html` and double-click it: it works offline, with no server and no installation.

| Path | What it is |
|---|---|
| `index.html` | The whole walkthrough in one file |
| `drawings/` | The 2D drawing of the 4th floor |
| `renders/` | Stills of every room and walkthrough screenshots |
| `renders/3d-source/` | Blender models and Python scripts, the viewer source, and the test scripts |
| `AI-3D-Ghar-Guide.pdf` | A step-by-step guide (in Hinglish) to making one of these yourself |

The notes below were written for the family while the house was being modelled.

---

## The walkthrough

`index.html` is the whole building as one file (32 MB): the street, the ground floor from your ground floor drawing (3 cars inside, the Crysta outside, the EV charger, the inverter and meters, a drawing room, a bedroom and two toilets), and four homes. Everything (the 3D engine, the model, the light, the textures) is inside it. It needs no internet, no server and no installation.

| Floor | Home of |
|---|---|
| 4th | Deepika Chachi: a living room seating 13 and dining for 10 in place of Bedroom-1, the kitchen open to both; a home theatre with 11 recliners behind its own wall, in place of Bedroom-2, the store and the washing area |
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

**Picture quality on a phone** is the same as on a laptop: the same sharpness, textures, shadows and reflections. It needs about 680 MB of graphics memory, which current phones have. If the browser reloads the page because the phone ran short of memory, it opens again in a lighter mode, and a message says so. To always use the lighter mode, add `?low` to the end of the address.

| | Laptop | Phone |
|---|---|---|
| Walk | W A S D or arrow keys, Shift to go faster | Push the round pad at the bottom left: up walks forward, down steps back, left and right turn. Push a little to go slowly, all the way to walk. The **Step** buttons move sideways and **Run** goes faster |
| Look | Click once and move the mouse (Esc frees it), or drag | Drag anywhere: the view turns the way your finger moves (drag right to turn right, down to look down). You can walk with one thumb and look with the other |
| Open a door, gate, drawer or wardrobe | Click it, or look at it and press E | Tap it |
| Choose another floor | **Building** button, or **Floors** to take the lift | the same |
| Turn the dollhouse | Drag, or the arrow keys. Scroll, or + and -, to come closer | Drag with one finger, pinch to come closer |
| Hide the buttons | H | Views → Hide buttons |
| Save a picture | P, or Views → Save picture | Views → Save picture |

## A version with your real street (on this computer only)

`real-street/index.html` is the same tour with your real street around the house, from OpenStreetMap. It shows where the house is, so it stays on this computer: it is not in git, on GitHub or on Vercel. Its notes and test results are in `real-street/README.md`.

## What is built

- **Four homes** from the First Floor (Opt.-2) drawing, with walls, doors, windows and room sizes to scale, furnished to match your renders. The 1st, 2nd and 3rd floors are the same.
- **4th floor living room for 20:** there is no Bedroom-1. The living room (23'0" × 16'0") has **13 seats**: two 4-seat sofas facing each other over two coffee tables, a 3-seater at the kitchen end and two armchairs by the main door, with a fan and an AC above. The panelled wall with LED strips stands behind the back sofa. The **dining table for 10** and its chandelier stand where Bedroom-1 was, open to the living room, so 23 people can sit in the open living and dining area. The wall between the kitchen and Bedroom-1 is gone too: the kitchen's right-hand counter is a **peninsula** with walnut flutes on its back and a marble **breakfast bar** with three stools on the dining side. Dressing room 1 is the way from the dining area to Toilet 1.
- **4th floor home theatre:** the 4th floor has no Bedroom-2, store or washing area. They are one theatre, 24'4½" × 16'0", that runs to the outer wall, and Dressing room 2 is its snack bar (7'0" × 7'6"). A 150" screen sits on the outer wall, and 11 recliners face it in three rows (4 on the floor, 4 on a 6½" step, 3 on a second step 1'1" up). There are tower, centre and rear speakers, a projector, a star ceiling, dark acoustic panels on the back wall and blackout curtains at the balcony door. The snack bar has a glass drinks fridge, popcorn and coffee machines. The theatre keeps its wall to the living room, but its **door moves 10'6"** along that wall to the corner by the main door, because the back sofa stands where the architect's door was. A new wall closes the old washing area off from the rear balcony. Toilet 2 is unchanged. The rear balcony door still opens.
- **Ground floor, from your ground floor drawing:** a 9'3" front setback behind the boundary wall, with a lit "House Of Daksh Batra" name on the solid part of the wall. There are three gates, all opening inwards: a 6' walk-in gate, a 9'4½" double car gate between two lamp pillars, and a 6' side gate.
- **Cars:** the parking (22'7" × 45'0") holds three cars where the drawing shows them, nose-in towards the rooms: the XEV 9e at the back on the left, next to the EV charger on the left side wall; the Hycross in the middle; and the XUV700 in front on the left. The Crysta is parked on the street, along the kerb outside the gate.
- **Inverter and meters** in the small bay in front of the lift (the drawing's second parking spot, 8'9" × 14'7"), where the bicycles were: a steel rack with 4 tall tubular batteries and the inverter on top, a distribution board above it, and a meter cabinet on the lift's front wall with 5 meters, one for each home and one for the lift and common lights. There is no generator.
- **Drawing room** (12'0" × 16'0") and **bedroom** (11'7½" × 16'0") behind the parking, each with a door from the parking and a slider to the rear setback. The bedroom has its own toilet (7'0" × 9'0"). The **outer toilet** (7'0" × 4'7½") opens from the rear setback.
- **Rear setback:** a paved open court behind the rooms with 7' walls, wall lights, a planter and a bench.
- **Outside:** the full front of the building with the real rooms visible behind the glass, the street, a park and neighbouring houses.
- **Walls and furniture stop you.** All six room doors (fewer on the 4th floor), both shower doors, both balcony sliders, the lift doors, wardrobes, kitchen units, drawers and the washing machines open. On the ground floor the four room doors, both sliders and all three gates open.
- **Minimap** with "you are here", room name labels with sizes, and a **Rooms** menu to jump to any room.
- **Tour**: 15 stops in a home (11 on the 4th floor), 14 stops on the ground floor. It ends in the dollhouse.
- **Dollhouse**: the floor from above with the roof off. Drag or use the arrow keys to turn it, scroll, pinch or press + and - to zoom, click a name to go there.
- **Floors**: the lift goes to all five levels, and the stairs run from the parking to the 4th floor. The street drops lower as you go up.
- **Light**: the real sun for Rohtak (28.90° N, 76.61° E) for any date and time, moving sunlight and shadows through the windows, and lamps that come on in the evening. "Play the day" runs a whole day. The menus follow the time in the house: light by day, dark from dusk.
- **For everyone**: the whole visit works with a keyboard alone, screen readers can read every button and room name, and if your device is set to reduce motion, the flights and slides are left out.
- **Views**: 38 saved views, each from the same camera position as the still of the same name (for example `kitchen_1` matches `renders/full_house/kitchen_1.jpg`). Number 1 of each room is the main one. Views of the kitchen, living room, both bedrooms and Dressing room 2 open on the 3rd floor, because the 4th floor is laid out differently. The other 4 of your 42 stills (`full_floor_*`) are pictures of the whole floor from above: use the Dollhouse for those.

## Room sizes used

| Room | Built | Note |
|---|---|---|
| Living + dining | 23'0" × 16'0" | no window on the plan |
| Kitchen | 11'3" × 13'4" | open to the living room; on the 4th floor also to the dining area |
| Wet kitchen | 11'3" × 6'0" | window 7'3" |
| Bedroom-1 (master) | 13'2" × 19'0" | 10'5" slider to the front balcony; the dining area on the 4th floor |
| Dressing room 1 | 7'0" × 6'10" | window 3'1" |
| Toilet 1 | 7'0" × 8'0" | no window on the plan |
| Stairs and lobby | 8'0" × 14'7½" | 8 treads of 10½" per flight |
| Lift | 6'3" × 5'7" | |
| Bedroom-2 | 16'0" × 16'0" | 11'3" slider to the rear balcony; part of the theatre on the 4th floor |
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
4. The drawing is the first floor. The 2nd and 3rd floors are identical. The 4th floor has the living room for 20 and the home theatre.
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
15. 4th floor: no Bedroom-1. A living room where about 20 people can sit (13 seats, and the dining table for 10 where Bedroom-1 was). The kitchen wall is removed (its counter is a peninsula), and Dressing room 1 and Toilet 1 stay.
16. The theatre keeps its wall and its 11 recliners. This is the only version of the 4th floor now. The two earlier ones (Bedroom-1 kept, and an open plan with a lounge) are no longer on the site, but they are still in the git history.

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
26. In `index.html` the street, park, trees and neighbouring houses are invented. `real-street/index.html`, on this computer only, has your real street.
27. The view heights assume 11'7" per floor.
28. The terrace is only seen from outside. The stairs stop below it with a message.

**4th floor**

29. The living room seating, the lamp tables and the rug are my design. The dining table, chairs and chandelier are the ones from the living room, moved.
30. The breakfast bar and its three stools are my design.
31. The kitchen's upper cupboards and microwave on the removed wall are gone, and the peninsula has a low 6" splash. The tall unit at its end stays and goes up to the ceiling.
32. The false ceiling runs flush across where the removed walls were.
33. The theatre door is moved from the architect's position to the corner by the main door (the opening runs from 7'3" to 10'9" along the wall), because the back sofa stands where it was. It opens into the theatre. In the walkthrough it is the same door as on the other floors, moved.
34. There is no TV in the living room: the 150" screen is in the theatre. Tell me if you want one, for example on the wall by the dining table.

## Check with your architect

- Store and washing can only be reached through Bedroom-2 (1st to 3rd floors).
- The Bedroom-2 door, fully open, stands across the first 11" of the store doorway.
- Ground floor: the car gate is 9'4½" between the pillars. That is enough for one car at a time, but the XEV 9e at the back left needs room to turn in past the XUV700. Check the turning space.
- 4th floor: the theatre removes the wall between Bedroom-2 and Dressing room 2 up to the toilet, and the walls of the store and the washing area. Check none of them is load-bearing. The new wall between the old washing area and the rear balcony stands on the slab, so check the slab can carry it.
- 4th floor: the walls of Bedroom-1 (to the kitchen and to the living room) are removed. Check none of them is load-bearing, and whether a beam will show where they were. The wall between the living room and the theatre stays, but its door opening moves 10'6" to the corner by the main door: check the new opening and its lintel, and that the old opening can be filled in.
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
- The 42 stills were not rendered again. They show one floor, without the new street, the parking or the new 4th floor.
- This version was tested on this Mac in Chromium at phone, tablet and laptop sizes, and in Safari on an iPhone simulator (iPhone 18 Pro Max, held upright and sideways). It was not tested on a physical phone, on Android, in Firefox, on Windows, or in Safari on a Mac since the redesign.

**Test results** (December 2026, after the redesign; the same tests ran on the offline page and on the online version)
- Every screen was looked at on a laptop, a tablet, and a phone held upright and sideways, and small phones down to 320 wide: nothing off the screen or cut off, no errors, and nothing jumps while loading.
- Safari on the iPhone simulator, with real taps: choosing a floor, the dollhouse, landing in a room, the Light menu, the walk pad, looking around, and the phone held sideways. No errors.
- An automatic accessibility scan (axe) finds nothing on any of the 11 screens it checks, on a laptop and on a phone. A whole visit with only the keyboard passes 19 of 19 checks, and 16 of 16 checks of the movement pass, with reduced motion on and off.
- Lighthouse, a tool that scores websites, run on this Mac against the version before the redesign: speed on a slow phone 32 to 33 before, 61 to 65 now; on a laptop 55 before, 75 to 81 now. Accessibility went from 92 to 100 and best practices from 0 to 100. The search score fell from 90 to 60 to 63, because the site asks search engines to stay away.
- Waiting time on a simulated connection: a laptop on 40 Mbit/s shows the building after 2.1 seconds (6.8 before), a slow phone on 10 Mbit/s after 7.3 seconds (22.4 before). On a first visit, preparing the graphics used to freeze the page for about 4 seconds in all; now it is about half a second.
- Slow and broken connections, online version: a floor chosen before its rooms have arrived opens by itself when they do. If a part fails to arrive the page says so, and choosing the floor again works.
- The walk pad on a phone-size screen (earlier rounds also checked a larger phone and one held sideways): forward, back, turning on the spot, walking in a curve, a small push walks slowly, stopping on release, both Step buttons, Run, and walking with one thumb while looking with the other. Dragging the picture turns the same way as the finger moves (right turns right, down looks down). The pad hides in the dollhouse and the tour.
- No button or message covers another at 11 screen sizes, from a small phone held sideways to a laptop.
- 29 of 29 checks with real clicks and keys: opening, picker, every panel, lift, gates, walking out of the gate to the street, tour, dollhouse.
- 55 of 55 checks of the layout: the 4th floor (the two steps under the back rows of recliners, the recliners, the living room sofas and the dining table in the way of walking, clear walkways down the theatre aisle, by the theatre door, in front of the screen, up to the door from the living room, by the main door, on the kitchen side, round the dining table and to Dressing room 1, the wall between the living room and the theatre solid except at the door 10'6" further east, the shut door stopping you in the doorway, the open door swinging into the theatre and letting you walk in from the living room, the names "Living room" (23'0" × 16'0", 13 seats), "Dining" and "Home theatre" (11 recliners) where you stand, and the right room names in the dollhouse), the open kitchen and the space where Bedroom-1 was (the 4th floor kitchen, living room and dining room shown, no bedroom furniture, Bedroom-1 door or wall cupboards over the peninsula, walking where the Bedroom-1 walls were, open sight from the kitchen and the dining room into the living room, clicking "Dining" in the dollhouse, the dollhouse cutting the ceilings off, and Bedroom-1 with its walls back on the 3rd floor), the theatre on the 4th floor, with no store, washing area or store door there, open floor where their walls were, the new wall to the rear balcony (and Bedroom-2, the store and the washing area still on the 3rd), every ground floor stop including the inverter and meters, the four room doors, both sliders and all three gates picked from where you would stand, walking through the door into the drawing room, and the Crysta outside with three cars inside.
- Walking on the 4th floor: the sofas, tables, lamps, dining chairs and recliners stop you, there is room to walk round every seating group and the dining table, and you can walk from the kitchen past the dining table and through the living room to the theatre door. With the door shut you stop in the doorway; open it and you walk through into the theatre aisle and up the side of the steps.
- Scripted visitors: 40 actions on a laptop-size screen and 39 on a phone-size screen (walking with the pad), with no errors and nobody stuck. The version before the redesign did 208 and 213, across all five levels, the ground floor rooms, the rear setback and the street.
- Tours: 14 stops on the ground floor, 11 on the 4th floor (the living room from the main door, the dining room and the theatre through its moved door are three of them), 15 on the others, each ending in the dollhouse and keeping clear of the furniture all the way.
- Stairs walked from the 4th floor down to the parking and out through the small gate to the footpath. The lift reached all five levels.
- The dollhouse fits, with no overlapping names, at 19 screen sizes from a phone held sideways to a wide monitor.
- 60 pictures a second on this Mac on the opening flight, the picker, a home, the dollhouse, the ground floor and the street, at laptop size and at phone size with full phone quality. The 4th floor rooms (the dining room, the living room, the theatre and the kitchen) were measured at 60 in the round before, with the same 4th floor. A real phone or an older laptop will be slower, and the page lowers its sharpness by itself to stay smooth.
- From an earlier round of tests (not repeated since): at iPhone Pro Max size in Chromium, full phone quality used about 620 MB of graphics memory after visiting three floors (the lighter mode about 350 MB). The 4th floor's sharper light adds about 60 MB at full quality (about 12 MB in the lighter mode), worked out from the texture sizes, so expect about 680 MB. On the iPhone simulator the full-quality page opened and walked with the pad. The simulator runs on this Mac's graphics chip, so a real phone's speed and memory are still untested.
- From the version before the redesign (not repeated since): opening the page again after a simulated out-of-memory reload switched to the lighter mode and showed the message. A normal reload stayed at full quality.
- The offline page makes no internet requests.

**Looks different from the stills**
- The cars are modelled from scratch to their real length, width and wheelbase. They are recognisable, but they are not the makers' own 3D models, and the small details are simplified. You cannot open them or see inside.
- The view from the windows and balconies is now the new street, so it differs from the stills.
- A browser draws about 60 pictures a second, and each still took minutes. So reflections are simpler, sun patches are softer, and small fabric detail is less sharp.
- Balcony glass seen from outside shows the room but does not mirror the street.
- Very close up you may see faint stripes on the bed throws, tiny dark dots at the foot of the ribbed mirror panels, and a dotted joint line on the living room TV panel.
- The mirrors show the room but not you.
- The two Bedroom-2 bedside pendants hang from a brass ceiling plate in the stills. In the walkthrough they still hang from a lit ceiling spot.

## The 42 stills

- `renders/walkthrough_previews/`: 21 pictures taken in the walkthrough: the building at dusk, the 4th floor (the theatre, its recliners and snack bar, the dollhouse, the living room from the main door, the living room towards the theatre door, the theatre from its door and the dining table) and 12 of the new ground floor (the Crysta outside, the front setback, the three cars, the inverter and meters, the drawing room, the bedroom, both toilets, the rear setback and the dollhouse). `ground_floor_overview.jpg` puts 12 ground floor views on one page.
- `drawings/4th_floor_living_for_20.pdf`: the 2D drawing of the 4th floor, made from the first floor drawing. Sheet 1 is the whole floor: the 13 seats in the living room with the panelled wall behind the back sofa, the dining table for 10 where Bedroom-1 was, the kitchen peninsula and breakfast bar, and the home theatre behind its wall with the door moved, its 11 recliners on two steps, the snack bar and the theatre electrical points. Sheet 2 is the living room and the theatre at a larger size, with a section through the three rows of recliners and a count of the seats on the floor. The two PNGs are pictures of the sheets. `4th_floor_living_for_20_proposal.png` is the first sketch of the idea, with the areas.
- `renders/full_house/` has the 42 stills from the corrected model: 9 ft false ceiling, no round dining lift, 2560 × 1440.

## Source

You do not need any of these to use `index.html`.

- `renders/3d-source/walkthrough/`: the model, the light baking and the viewer code of the walkthrough. `site/` is the ground floor, cars and street (`rooms.py` the drawing room, bedroom and toilets, `front.py` the setback and gates). `drawings/` makes the 4th floor drawing (`draw4_v3.py`). `theatre/` is the 4th floor: the theatre, the open kitchen (`open4.py`) and the living room and dining (`hall4.py`).
- `renders/3d-source/full_house_9ft/`: the Blender model and scripts of the new stills.
