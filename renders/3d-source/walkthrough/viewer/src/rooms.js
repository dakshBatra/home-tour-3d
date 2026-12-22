// Everything the viewer knows about each room and spot, in one place. To add or rename a room, change it here.
//
//   name, size   what the label and the menus say        short      the name on the dollhouse
//   stand        where you stand when you jump there: x, y, then the point you look at, x, y (and how far up or down)
//   stand4       the same on the 4th floor, where it differs
//   tag          where the name sits on the dollhouse: x, y
//   stills       the room's name in the still pictures (renders/full_house), used by Saved views
//   exposure     how bright the camera sets the room, in stops
//   white        which white balance from the bake the room uses
//   dark         true when the room has no window of its own, so its lamps stay on in the daytime
//   on4          the room that takes this one's place on the 4th floor
//
// Distances are in feet. x runs from the left of the house to the right, y from the street to the back.
// The order of the rows is the order of the names on the dollhouse.
const ROOMS = {
  living: {
    name: 'Living room',
    size: '23′0″ × 16′0″',
    short: 'Living',
    stand: [2.2, 22.4, 4.6, 33],
    stand4: [9.6, 24, -9, 33.5],
    tag: [4.5, 27.5],
    stills: 'living',
    exposure: 0.5,
    white: 'living',
    dark: true,
  },
  living4: { name: 'Living room', size: '23′0″ × 16′0″, 13 seats, open to the dining', short: 'Living', tag: [4.5, 27.5] },
  dining: { name: 'Dining area', size: 'part of the living room', stand: [-1.2, 22.2, -8, 31], tag: [-7, 27.5], stills: 'dining' },
  kitchen: {
    name: 'Kitchen',
    size: '11′3″ × 13′4″',
    short: 'Kitchen',
    stand: [-6.2, 18.2, -6.2, 4],
    tag: [-6, 12.7],
    stills: 'kitchen',
    exposure: 0.1,
    white: 'kitchen',
    dark: true,
  },
  wet: { name: 'Wet kitchen', size: '11′3″ × 6′0″', short: 'Wet kitchen', stand: [-6, 8.4, -6, 0], tag: [-6, 3] },
  bed1: {
    name: 'Master bedroom (Bedroom-1)',
    size: '13′2″ × 19′0″',
    short: 'Master bedroom',
    stand: [3, 14.6, 9.5, 6],
    tag: [6.5, 9.5],
    stills: 'master_bedroom',
    exposure: 0,
    white: 'master',
  },
  lounge: {
    name: 'Dining',
    size: '13′2″ × 19′0″, table for 10 by the breakfast bar',
    short: 'Dining',
    stand: [3.2, 17.6, 9.5, 6.5],
    tag: [6.5, 9.5],
  },
  dress1: {
    name: 'Dressing room 1',
    size: '7′0″ × 6′10″',
    short: 'Dress 1',
    stand: [14.9, 2, 18.6, 4.6],
    tag: [17, 3.4],
    stills: 'dress1',
    exposure: 0.2,
    white: 'dress1',
  },
  toilet1: {
    name: 'Toilet 1',
    size: '7′0″ × 8′0″',
    short: 'Toilet 1',
    stand: [14.9, 8.6, 18.4, 13.6],
    tag: [17, 11.2],
    stills: 'toilet1',
    exposure: 0.4,
    white: 'toilet1',
    dark: true,
  },
  lift: { name: 'Lift', size: '6′3″ × 5′7″', short: 'Lift', tag: [17, 18.8], exposure: -0.6, white: 'stairs', dark: true },
  stairs: {
    name: 'Stairs & lift lobby',
    size: '8′0″ × 14′7½″',
    short: 'Stairs',
    stand: [15.2, 24.6, 17.5, 33],
    tag: [16.2, 30],
    stills: 'stairs',
    exposure: 0.2,
    white: 'stairs',
    dark: true,
  },
  bed2: {
    name: 'Bedroom-2',
    size: '16′0″ × 16′0″',
    short: 'Bedroom-2',
    stand: [0.2, 39.6, 7.5, 48],
    tag: [4.7, 43.7],
    stills: 'bedroom2',
    exposure: -0.1,
    white: 'bedroom2',
    on4: 'theatre',
  },
  dress2: {
    name: 'Dressing room 2',
    size: '7′0″ × 7′6″',
    short: 'Dress 2',
    stand: [14.6, 39.3, 18.6, 42.2],
    tag: [16.6, 41.1],
    stills: 'dress2',
    exposure: 0.35,
    white: 'dress2',
    on4: 'theatre',
  },
  toilet2: {
    name: 'Toilet 2',
    size: '7′0″ × 9′9″',
    short: 'Toilet 2',
    stand: [14.9, 46.4, 18, 53.2],
    tag: [16.6, 50.1],
    stills: 'toilet2',
    exposure: 0.3,
    white: 'toilet2',
  },
  store: {
    name: 'Store',
    size: '8′0″ × 10′0″',
    short: 'Store',
    stand: [-5.4, 40, -10.6, 41],
    tag: [-7.6, 40.7],
    stills: 'store',
    exposure: 0.5,
    white: 'store',
    on4: 'theatre',
  },
  wash: {
    name: 'Washing area',
    size: '8′0″ × 9′0″',
    short: 'Washing',
    stand: [-4.8, 53.2, -9.6, 47.6],
    tag: [-7.6, 49.2],
    stills: 'washing',
    exposure: -0.35,
    white: 'washing',
    on4: 'theatre',
  },
  fbal: {
    name: 'Front balcony (west)',
    size: '32′10″ × 5′0″',
    short: 'Front balcony',
    stand: [9.7, -2.3, -3, -3.9],
    tag: [4.4, -2.9],
    stills: 'front_balcony',
    exposure: -0.5,
    white: 'front',
  },
  rbal: {
    name: 'Rear balcony (east)',
    size: '24′9″ × 3′3″',
    short: 'Rear balcony',
    stand: [0.6, 53.4, 9, 54],
    tag: [4.5, 53.7],
    stills: 'rear_balcony',
    exposure: -0.5,
    white: 'rear',
  },
  theatre: {
    name: 'Home theatre',
    size: '24′4½″ × 16′0″ and 7′0″ × 7′6″, 11 recliners',
    short: 'Theatre',
    stand: [10.6, 38.6, -11, 45.6],
    tag: [0.8, 44.5],
    exposure: 0.3,
    white: 'bedroom2',
    dark: true,
  },
  ext: { exposure: -0.2, white: 'front' },
};

// the ground floor: rooms, cars and other spots. 'note' is the small line under the name
const GROUND = {
  util: {
    name: 'Inverter & meters',
    note: 'Batteries, inverter, meter board',
    short: 'Inverter',
    stand: [9, 6, 17.6, 14.4, -0.1],
    tag: [16.4, 13.2],
  },
  xev: {
    name: 'Mahindra XEV 9e',
    note: 'Bay 1, rear left, by the EV charger',
    short: 'XEV 9e',
    stand: [-2.4, 11, -6.8, 26.5, -0.1],
    tag: [-7.2, 25.6],
  },
  xuv: { name: 'Mahindra XUV700', note: 'Bay 3, front left', short: 'XUV700', stand: [2.6, 3.6, -7.2, 9.5, -0.12], tag: [-7.2, 9] },
  hycross: { name: 'Toyota Innova Hycross', note: 'Bay 2, middle', short: 'Innova Hycross', stand: [7.8, 12, 0.6, 22, -0.12], tag: [0.6, 23] },
  crysta: {
    name: 'Toyota Innova Crysta',
    note: 'Parked outside the gate',
    short: 'Innova Crysta',
    stand: [11.5, -31.8, -4.8, -25.3, -0.1],
    tag: [-4.8, -25.3],
  },
  stairs: { name: 'Stairs & lift lobby', note: 'Ground floor', short: 'Stairs', stand: [15, 24.6, 17.5, 33, -0.04], tag: [17.4, 33] },
  lift: { name: 'Lift', note: '', tag: [17.6, 17.6] },
  lobby: { name: 'Lift lobby door', note: 'Name board', short: 'Lobby door', stand: [6.4, 22.2, 14, 24.4, -0.02], tag: [5.5, 21.5] },
  gdrg: {
    name: 'Drawing room',
    note: '12′0″ × 16′0″',
    short: 'Drawing room',
    stand: [-1.6, 37.3, -8.5, 47, -0.06],
    tag: [-5.2, 43.7],
    exposure: 0.15,
    white: 'living',
  },
  groom: {
    name: 'Bedroom',
    note: '11′7½″ × 16′0″',
    short: 'Bedroom',
    stand: [3, 37.4, 10, 46, -0.07],
    tag: [6.9, 44.5],
    exposure: 0.15,
    white: 'bedroom2',
  },
  gbath: {
    name: 'Toilet',
    note: '7′0″ × 9′0″, attached to the bedroom',
    short: 'Toilet',
    stand: [14.4, 39.2, 18.6, 44.5, -0.15],
    tag: [16.6, 42.2],
    exposure: 0.3,
    white: 'toilet2',
  },
  gwc: {
    name: 'Outer toilet',
    note: '7′0″ × 4′7½″, door from the rear setback',
    short: 'Outer toilet',
    stand: [14.4, 49.6, 19.8, 48.9, -0.18],
    tag: [16.6, 49.4],
    exposure: 0.3,
    white: 'toilet2',
  },
  grear: {
    name: 'Rear setback',
    note: 'Open court behind the rooms',
    short: 'Rear setback',
    stand: [-7.5, 54.6, 10, 54.2, -0.03],
    tag: [4.4, 55.3],
    exposure: -0.1,
    white: 'front',
  },
  gyard: {
    name: 'Front setback',
    note: 'Gates and the name wall',
    short: 'Setback',
    stand: [9.4, -7.4, 5.5, 10, -0.03],
    tag: [9.4, -5],
    exposure: -0.1,
    white: 'front',
  },
  gate: { name: 'Main gate', note: 'from the street', stand: [9.4, -31, 9.4, 0, 0.14] },
  street: { name: 'Street', note: 'look back at the house', stand: [6, -40, 4.6, 0, 0.42], exposure: -0.1, white: 'front' },
  gpark: { name: 'Stilt parking', note: '3 cars inside', exposure: 0.25, white: 'front' },
  gl: { dark: true },
};

// a lookup of one detail for every room that has it: details(ROOMS, 'short').kitchen is 'Kitchen'
const details = (table, key) =>
  Object.fromEntries(
    Object.entries(table)
      .filter(([, r]) => key in r)
      .map(([k, r]) => [k, r[key]]),
  );
const labels = (table, line2) =>
  Object.fromEntries(
    Object.entries(table)
      .filter(([, r]) => 'name' in r)
      .map(([k, r]) => [k, [r.name, r[line2]]]),
  );

const NAMES = labels(ROOMS, 'size'),
  SHORT = details(ROOMS, 'short'),
  JUMP = details(ROOMS, 'stand'),
  JUMP4 = details(ROOMS, 'stand4'),
  TAGP = details(ROOMS, 'tag');
const GN = labels(GROUND, 'note'),
  GSH = details(GROUND, 'short'),
  GJ = details(GROUND, 'stand'),
  GTAG = details(GROUND, 'tag');
const EXP = { ...details(ROOMS, 'exposure'), ...details(GROUND, 'exposure') },
  WBK = { ...details(ROOMS, 'white'), ...details(GROUND, 'white') };
const DARK = [...Object.keys(details(ROOMS, 'dark')), ...Object.keys(details(GROUND, 'dark'))];
const MP4 = details(ROOMS, 'on4');
// still picture name -> room, and back. The dining area is part of the living room
const VW = details(ROOMS, 'stills'),
  VR = Object.fromEntries(Object.entries(VW).map(([k, v]) => [v, k == 'dining' ? 'living' : k]));
const JP = k => (S.floor == 4 && JUMP4[k]) || JUMP[k];

// which rooms join which, and the door between them (0: a wall you can never see through, nothing: always open)
const PORT = [
  ['living', 'kitchen'],
  ['kitchen', 'bed1', 'Master bedroom door'],
  ['living', 'stairs', 'Main door'],
  ['living', 'bed2', 'Bedroom-2 door'],
  ['bed2', 'store', 'Store door'],
  ['bed2', 'dress2'],
  ['dress2', 'toilet2', 'toilet2'],
  ['bed1', 'dress1'],
  ['dress1', 'toilet1', 'toilet1'],
  ['bed1', 'fbal'],
  ['kitchen', 'fbal'],
  ['dress1', 'fbal'],
  ['bed2', 'rbal'],
  ['rbal', 'wash'],
  ['stairs', 'lift', 'lift'],
  ['store', 'rbal', 0],
  ['wash', 'bed2', 0],
];
