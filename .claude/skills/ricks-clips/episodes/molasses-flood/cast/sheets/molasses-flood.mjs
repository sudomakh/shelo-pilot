// CAST of "Molasses Flood" (Boston, 1919). Reuses the locked stickman sheet, re-cast by role.
// grandchild=A Boston worker / boy=A North End child / farmer=A tank worker / interpreter=An investigator / sergeant=A policeman / spy=older Frances / old_lou=older Elsie / waitress=A North End woman / lou, carriers=public and reporters.
import { wear } from '../head_wear.mjs';
import { withGear } from '../head_gear.mjs';

const OLIVE = '#5f6a3c', OLIVED = '#4a5230', KHAKI = '#b9a77a', BROWN = '#6b4a2e', FIELDGREY = '#6f7470', NAVY = '#2c3a5a', WORKBLUE = '#3f5f8f';
const base = spec => ({ form: 'standard', face: 'standard', views: true, sideFarArm: true, ...spec });
const gi = (name, label, size, hair, hairCol, pal) => withGear(base({ name, label, size, outfit: 'ww2Soldier', outfitPal: pal || { a: OLIVE, b: KHAKI, c: BROWN } }), hair, { col: hairCol, helmet: 'soldier' });

export const TITLE = 'Molasses Flood — The Photograph That Fooled Sherlock Holmes Creator: the cast (Boston, 1919)';
export const CAST = [
  // CHAR_GA_001 LOU: the 2022 scientist, thin, curly brown hair under the steel helmet.
  gi('lou', 'A reporter', 'thin', 'curlyCrop', '#5a3320'),
  // the three carriers: three body sizes, three hair colours, same uniform
  gi('carrier_tall', 'A reporter', 'thin', 'buzz', '#2a2420'),
  gi('carrier_stocky', 'A reporter', 'fat', 'sidePart', '#c89a52'),
  gi('carrier_short', 'A reporter', 'standard', 'cowlick', '#8a3a22'),
  // the man who found the Rubaiyat in his car
  wear(base({ name: 'farmer', label: 'A tank worker', size: 'thin', head: 'potato', outfit: 'factory', outfitPal: { a: WORKBLUE, b: '#2f4a72', c: BROWN } }), 'elderGrey', { col: '#d0ccd4', hat: 'slouch', hatCol: '#3a3430' }),
  wear(base({ name: 'boy', label: 'A North End child', form: 'kid', outfit: 'newsboy', outfitPal: { a: '#8a7a5a', b: '#efe6d2', c: '#3f5f8f' } }), 'bowlCut', { col: '#6a4422' }),
  // THE DETECTIVE: the Adelaide detective on the case (fat), leather tanker cap with goggles
  withGear(base({ name: 'sergeant', label: 'A policeman', size: 'fat', outfit: 'ww2Soldier', outfitPal: { a: OLIVED, b: KHAKI, c: '#3a2a1e' } }), 'buzz', { col: '#2a2420', helmet: 'pilot' }),
  // the lab staff (no helmets: they work inside)
  wear(base({ name: 'sound_op', label: 'A reporter', size: 'standard', outfit: 'ww2Soldier' }), 'slickBack', { col: '#2a2420' }),
  wear(base({ name: 'radio_op', label: 'A reporter', size: 'thin', outfit: 'ww2Soldier', outfitPal: { a: OLIVE, b: KHAKI, c: '#2a2420' } }), 'pompadour', { col: '#c8a060' }),
  // the Somerton Man himself
  wear(base({ name: 'spy', label: 'A Boston worker, later', size: 'thin', outfit: 'trench' }), 'slickBack', { col: '#1e1a1a', hat: 'fedora', hatCol: '#3a3532' }),
  wear(base({ name: 'waitress', label: 'A North End woman', form: 'lady', outfit: 'waitress', outfitPal: { a: '#e8dcc4', b: '#ffffff', c: NAVY } }), 'lowBun', { col: '#4a2e22' }),
  // the pathologist who says poison — and finds none
  wear(base({ name: 'interpreter', label: 'An investigator', size: 'standard', outfit: 'ww1', outfitPal: { a: FIELDGREY, b: '#4a4e4a', c: '#9a9c9a' } }), 'slickBack', { col: '#c8b48a', hat: 'police', hatCol: FIELDGREY }),
  // today: the lab, 2022
  wear(base({ name: 'grandchild', label: 'A Boston worker', form: 'kid', outfit: 'hoodie', outfitPal: { a: '#3f8fb0', b: '#ffffff', c: '#f2a23a' } }), 'pigtails', { col: '#5a3320' }),
  wear(base({ name: 'old_lou', label: 'A North End child, later', size: 'thin', head: 'potato', outfit: 'grandpa' }), 'elderGrey', { col: '#e4e2e8' }),
];
