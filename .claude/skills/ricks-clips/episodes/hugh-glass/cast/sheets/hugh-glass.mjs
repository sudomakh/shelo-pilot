// CAST of "Hugh Glass — Left for Dead, He Crawled 200 Miles" (Grand River, 1823). Reuses the locked stickman sheet, re-cast by role.
// spy=Hugh Glass / sergeant=John Fitzgerald / boy=Jim Bridger / farmer, lou, carriers=trappers / interpreter=fort trader / waitress=settler woman.
import { wear } from '../head_wear.mjs';
import { withGear } from '../head_gear.mjs';

const OLIVE = '#5f6a3c', OLIVED = '#4a5230', KHAKI = '#b9a77a', BROWN = '#6b4a2e', FIELDGREY = '#6f7470', NAVY = '#2c3a5a', WORKBLUE = '#3f5f8f';
const base = spec => ({ form: 'standard', face: 'standard', views: true, sideFarArm: true, ...spec });
const gi = (name, label, size, hair, hairCol, pal) => withGear(base({ name, label, size, outfit: 'ww2Soldier', outfitPal: pal || { a: OLIVE, b: KHAKI, c: BROWN } }), hair, { col: hairCol, helmet: 'soldier' });

export const TITLE = 'Hugh Glass — Left for Dead, He Crawled 200 Miles: the cast (Grand River, 1823)';
export const CAST = [
  // CHAR_GA_001 LOU: the 2022 scientist, thin, curly brown hair under the steel helmet.
  gi('lou', 'A trapper', 'thin', 'curlyCrop', '#5a3320'),
  // the three carriers: three body sizes, three hair colours, same uniform
  gi('carrier_tall', 'A trapper', 'thin', 'buzz', '#2a2420'),
  gi('carrier_stocky', 'A trapper', 'fat', 'sidePart', '#c89a52'),
  gi('carrier_short', 'A trapper', 'standard', 'cowlick', '#8a3a22'),
  // the man who found the Rubaiyat in his car
  wear(base({ name: 'farmer', label: 'A trapper', size: 'thin', head: 'potato', outfit: 'factory', outfitPal: { a: WORKBLUE, b: '#2f4a72', c: BROWN } }), 'elderGrey', { col: '#d0ccd4', hat: 'slouch', hatCol: '#3a3430' }),
  wear(base({ name: 'boy', label: 'Jim Bridger', form: 'kid', outfit: 'newsboy', outfitPal: { a: '#8a7a5a', b: '#efe6d2', c: '#3f5f8f' } }), 'bowlCut', { col: '#6a4422' }),
  // THE DETECTIVE: the Adelaide detective on the case (fat), leather tanker cap with goggles
  withGear(base({ name: 'sergeant', label: 'John Fitzgerald', size: 'fat', outfit: 'ww2Soldier', outfitPal: { a: OLIVED, b: KHAKI, c: '#3a2a1e' } }), 'buzz', { col: '#2a2420', helmet: 'pilot' }),
  // the lab staff (no helmets: they work inside)
  wear(base({ name: 'sound_op', label: 'A trapper', size: 'standard', outfit: 'ww2Soldier' }), 'slickBack', { col: '#2a2420' }),
  wear(base({ name: 'radio_op', label: 'A trapper', size: 'thin', outfit: 'ww2Soldier', outfitPal: { a: OLIVE, b: KHAKI, c: '#2a2420' } }), 'pompadour', { col: '#c8a060' }),
  // the Somerton Man himself
  wear(base({ name: 'spy', label: 'Hugh Glass', size: 'thin', outfit: 'trench' }), 'slickBack', { col: '#1e1a1a', hat: 'fedora', hatCol: '#3a3532' }),
  wear(base({ name: 'waitress', label: 'A settler woman', form: 'lady', outfit: 'waitress', outfitPal: { a: '#e8dcc4', b: '#ffffff', c: NAVY } }), 'lowBun', { col: '#4a2e22' }),
  // the pathologist who says poison — and finds none
  wear(base({ name: 'interpreter', label: 'A fort trader', size: 'standard', outfit: 'ww1', outfitPal: { a: FIELDGREY, b: '#4a4e4a', c: '#9a9c9a' } }), 'slickBack', { col: '#c8b48a', hat: 'police', hatCol: FIELDGREY }),
  // today: the lab, 2022
  wear(base({ name: 'grandchild', label: 'A fort child', form: 'kid', outfit: 'hoodie', outfitPal: { a: '#3f8fb0', b: '#ffffff', c: '#f2a23a' } }), 'pigtails', { col: '#5a3320' }),
  wear(base({ name: 'old_lou', label: 'An old trapper', size: 'thin', head: 'potato', outfit: 'grandpa' }), 'elderGrey', { col: '#e4e2e8' }),
];
