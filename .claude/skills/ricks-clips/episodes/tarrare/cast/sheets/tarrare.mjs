// CAST of "Tarrare — The Man Who Could Never Stop Eating" (France, 1790s). Reuses the Ghost Army sheet: same stickmen, re-cast.
//  spy = Tarrare / sergeant = General de Beauharnais / surgeon-major Courville / waitress = a Paris spectator / hospital nurse
//  boy = a young soldier / farmer = the travelling charlatan / interpreter = a surgeon at Soultz
//  lou + carriers = soldiers, surgeons, and Prussians
// film.json: "puppet_pkg": ["cast", "<skill>/templates/vector2d_characters/code"]. Built ONLY from the locked kit (outfit_lib, head_wear, head_gear, hair_lib).
// PERIOD NOTE 1790s France: the kit has no period dress; the stickmen are re-cast by role, not by costume —
//  the story reads through the staging (Paris street, Soultz hospital, army camp, Prussian prison), never through period uniforms.
// COLOUR: warm Paris ambers and cold prison-blue; the ONE accent of the film is the wooden box with the secret inside.
import { wear } from '../head_wear.mjs';
import { withGear } from '../head_gear.mjs';

const OLIVE = '#5f6a3c', OLIVED = '#4a5230', KHAKI = '#b9a77a', BROWN = '#6b4a2e', FIELDGREY = '#6f7470', NAVY = '#2c3a5a', WORKBLUE = '#3f5f8f';
const base = spec => ({ form: 'standard', face: 'standard', views: true, sideFarArm: true, ...spec });
const gi = (name, label, size, hair, hairCol, pal) => withGear(base({ name, label, size, outfit: 'ww2Soldier', outfitPal: pal || { a: OLIVE, b: KHAKI, c: BROWN } }), hair, { col: hairCol, helmet: 'soldier' });

export const TITLE = 'Tarrare — The Man Who Could Never Stop Eating: the cast (France, 1790s)';
export const CAST = [
  // CHAR_GA_001 LOU: a soldier in the camp, thin, curly brown hair under the steel helmet.
  gi('lou', 'Lou, a soldier in the camp', 'thin', 'curlyCrop', '#5a3320'),
  // the three carriers: three body sizes, three hair colours, same uniform
  gi('carrier_tall', 'Tall Prussian guard', 'thin', 'buzz', '#2a2420'),
  gi('carrier_stocky', 'Stocky Prussian guard', 'fat', 'sidePart', '#c89a52'),
  gi('carrier_short', 'Short surgeon at Soultz', 'standard', 'cowlick', '#8a3a22'),
  // the travelling charlatan
  wear(base({ name: 'farmer', label: 'The travelling charlatan', size: 'thin', head: 'potato', outfit: 'factory', outfitPal: { a: WORKBLUE, b: '#2f4a72', c: BROWN } }), 'elderGrey', { col: '#d0ccd4', hat: 'slouch', hatCol: '#3a3430' }),
  wear(base({ name: 'boy', label: 'A young soldier', form: 'kid', outfit: 'newsboy', outfitPal: { a: '#8a7a5a', b: '#efe6d2', c: '#3f5f8f' } }), 'bowlCut', { col: '#6a4422' }),
  // THE GENERAL / SURGEON: General de Beauharnais and surgeon-major Courville (fat), leather tanker cap with goggles
  withGear(base({ name: 'sergeant', label: 'General de Beauharnais / surgeon-major Courville', size: 'fat', outfit: 'ww2Soldier', outfitPal: { a: OLIVED, b: KHAKI, c: '#3a2a1e' } }), 'buzz', { col: '#2a2420', helmet: 'pilot' }),
  // the sonic and radio specialists (no helmets: they work inside)
  wear(base({ name: 'sound_op', label: 'Hospital orderly', size: 'standard', outfit: 'ww2Soldier' }), 'slickBack', { col: '#2a2420' }),
  wear(base({ name: 'radio_op', label: 'Camp cook', size: 'thin', outfit: 'ww2Soldier', outfitPal: { a: OLIVE, b: KHAKI, c: '#2a2420' } }), 'pompadour', { col: '#c8a060' }),
  // Tarrare himself
  wear(base({ name: 'spy', label: 'Tarrare, the man who could never stop eating', size: 'thin', outfit: 'trench' }), 'slickBack', { col: '#1e1a1a', hat: 'fedora', hatCol: '#3a3532' }),
  wear(base({ name: 'waitress', label: 'A Paris spectator / hospital nurse', form: 'lady', outfit: 'waitress', outfitPal: { a: '#e8dcc4', b: '#ffffff', c: NAVY } }), 'lowBun', { col: '#4a2e22' }),
  // the surgeon who watches Tarrare swallow the eel
  wear(base({ name: 'interpreter', label: 'A surgeon at Soultz', size: 'standard', outfit: 'ww1', outfitPal: { a: FIELDGREY, b: '#4a4e4a', c: '#9a9c9a' } }), 'slickBack', { col: '#c8b48a', hat: 'police', hatCol: FIELDGREY }),
  // today: Versailles, 1798
  wear(base({ name: 'grandchild', label: 'A child in Versailles (1798)', form: 'kid', outfit: 'hoodie', outfitPal: { a: '#3f8fb0', b: '#ffffff', c: '#f2a23a' } }), 'pigtails', { col: '#5a3320' }),
  wear(base({ name: 'old_lou', label: 'An old soldier remembering Tarrare', size: 'thin', head: 'potato', outfit: 'grandpa' }), 'elderGrey', { col: '#e4e2e8' }),
];
