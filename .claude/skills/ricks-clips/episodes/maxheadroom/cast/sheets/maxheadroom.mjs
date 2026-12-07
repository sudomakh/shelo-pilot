// CAST of "The Max Headroom Broadcast Hijack" (Chicago, 22 November 1987). Reuses the Ghost Army sheet: same stickmen, re-cast.
//  spy = the pirate in the rubber mask / sergeant = a WGN engineer / waitress = the woman with the flyswatter
//  boy = a viewer at home / farmer = the nine o'clock news anchor / interpreter = a Doctor Who viewer
//  lou + carriers = viewers at home, engineers, and FCC men
// film.json: "puppet_pkg": ["cast", "<skill>/templates/vector2d_characters/code"]. Built ONLY from the locked kit (outfit_lib, head_wear, head_gear, hair_lib).
// PERIOD NOTE 1987 Chicago: the kit has no period dress; the stickmen are re-cast by role, not by costume —
//  the story reads through the staging (living room, news studio, rooftop transmitter, control room), never through period uniforms.
// COLOUR: warm living-room ambers and cold TV-blue; the ONE accent of the film is the rubber mask staring out of the screen.
import { wear } from '../head_wear.mjs';
import { withGear } from '../head_gear.mjs';

const OLIVE = '#5f6a3c', OLIVED = '#4a5230', KHAKI = '#b9a77a', BROWN = '#6b4a2e', FIELDGREY = '#6f7470', NAVY = '#2c3a5a', WORKBLUE = '#3f5f8f';
const base = spec => ({ form: 'standard', face: 'standard', views: true, sideFarArm: true, ...spec });
const gi = (name, label, size, hair, hairCol, pal) => withGear(base({ name, label, size, outfit: 'ww2Soldier', outfitPal: pal || { a: OLIVE, b: KHAKI, c: BROWN } }), hair, { col: hairCol, helmet: 'soldier' });

export const TITLE = 'The Max Headroom Broadcast Hijack: the cast (Chicago, 22 November 1987)';
export const CAST = [
  // CHAR_GA_001 LOU: a viewer at home, thin, curly brown hair under the steel helmet.
  gi('lou', 'Lou, a viewer at home', 'thin', 'curlyCrop', '#5a3320'),
  // the three carriers: three body sizes, three hair colours, same uniform
  gi('carrier_tall', 'Tall FCC man', 'thin', 'buzz', '#2a2420'),
  gi('carrier_stocky', 'Stocky viewer', 'fat', 'sidePart', '#c89a52'),
  gi('carrier_short', 'Short engineer', 'standard', 'cowlick', '#8a3a22'),
  // the news anchor
  wear(base({ name: 'farmer', label: 'The nine o\'clock news anchor', size: 'thin', head: 'potato', outfit: 'factory', outfitPal: { a: WORKBLUE, b: '#2f4a72', c: BROWN } }), 'elderGrey', { col: '#d0ccd4', hat: 'slouch', hatCol: '#3a3430' }),
  wear(base({ name: 'boy', label: 'A viewer at home, a kid', form: 'kid', outfit: 'newsboy', outfitPal: { a: '#8a7a5a', b: '#efe6d2', c: '#3f5f8f' } }), 'bowlCut', { col: '#6a4422' }),
  // THE ENGINEER: a WGN engineer (fat), leather tanker cap with goggles
  withGear(base({ name: 'sergeant', label: 'A WGN engineer', size: 'fat', outfit: 'ww2Soldier', outfitPal: { a: OLIVED, b: KHAKI, c: '#3a2a1e' } }), 'buzz', { col: '#2a2420', helmet: 'pilot' }),
  // the sonic and radio specialists (no helmets: they work inside)
  wear(base({ name: 'sound_op', label: 'Sound operator', size: 'standard', outfit: 'ww2Soldier' }), 'slickBack', { col: '#2a2420' }),
  wear(base({ name: 'radio_op', label: 'Radio operator', size: 'thin', outfit: 'ww2Soldier', outfitPal: { a: OLIVE, b: KHAKI, c: '#2a2420' } }), 'pompadour', { col: '#c8a060' }),
  // the pirate
  wear(base({ name: 'spy', label: 'The pirate in the rubber mask', size: 'thin', outfit: 'trench' }), 'slickBack', { col: '#1e1a1a', hat: 'fedora', hatCol: '#3a3532' }),
  wear(base({ name: 'waitress', label: 'The woman with the flyswatter', form: 'lady', outfit: 'waitress', outfitPal: { a: '#e8dcc4', b: '#ffffff', c: NAVY } }), 'lowBun', { col: '#4a2e22' }),
  // the Doctor Who viewer who sees the pirate return
  wear(base({ name: 'interpreter', label: 'A Doctor Who viewer', size: 'standard', outfit: 'ww1', outfitPal: { a: FIELDGREY, b: '#4a4e4a', c: '#9a9c9a' } }), 'slickBack', { col: '#c8b48a', hat: 'police', hatCol: FIELDGREY }),
  // today: the living room, 38 years later
  wear(base({ name: 'grandchild', label: 'Grandchild (today)', form: 'kid', outfit: 'hoodie', outfitPal: { a: '#3f8fb0', b: '#ffffff', c: '#f2a23a' } }), 'pigtails', { col: '#5a3320' }),
  wear(base({ name: 'old_lou', label: 'Lou at 75 (today)', size: 'thin', head: 'potato', outfit: 'grandpa' }), 'elderGrey', { col: '#e4e2e8' }),
];
