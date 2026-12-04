// CAST of "The Green Children of Woolpit" (Suffolk, 12th century). Reuses the Ghost Army sheet: same stickmen, re-cast.
//  boy = the green boy / waitress = Agnes, the green girl (grown, telling her tale)
//  sergeant = Richard de Calne, the landowner who takes them in / interpreter = the priest who baptises them
//  farmer = the lead harvester / lou + carriers = harvesters and villagers
//  spy = William of Newburgh, the chronicler monk who writes it down.
// film.json: "puppet_pkg": ["cast", "<skill>/templates/vector2d_characters/code"]. Built ONLY from the locked kit (outfit_lib, head_wear, head_gear, hair_lib).
// PERIOD NOTE 12th century: the kit has no medieval dress; the stickmen are re-cast by role, not by costume —
//  the story reads through the staging (harvest field, village, cottage, the green land), never through period uniforms.
// COLOUR: harvest golds and village greens; the ONE accent of the film is the green of the children (St Martin's Land, all green).
import { wear } from '../head_wear.mjs';
import { withGear } from '../head_gear.mjs';

const OLIVE = '#5f6a3c', OLIVED = '#4a5230', KHAKI = '#b9a77a', BROWN = '#6b4a2e', FIELDGREY = '#6f7470', NAVY = '#2c3a5a', WORKBLUE = '#3f5f8f';
const base = spec => ({ form: 'standard', face: 'standard', views: true, sideFarArm: true, ...spec });
const gi = (name, label, size, hair, hairCol, pal) => withGear(base({ name, label, size, outfit: 'ww2Soldier', outfitPal: pal || { a: OLIVE, b: KHAKI, c: BROWN } }), hair, { col: hairCol, helmet: 'soldier' });

export const TITLE = 'The Green Children of Woolpit: the cast (Suffolk, 12th century)';
export const CAST = [
  // CHAR_GA_001 LOU, the hero: young artist-soldier, thin, curly brown hair under the steel helmet. Signature (polish stage): a paint smear on the helmet + pencil behind the ear.
  gi('lou', 'Lou, harvester (hero)', 'thin', 'curlyCrop', '#5a3320'),
  // the three carriers: three body sizes, three hair colours, same uniform
  gi('carrier_tall', 'Tall villager', 'thin', 'buzz', '#2a2420'),
  gi('carrier_stocky', 'Stocky villager', 'fat', 'sidePart', '#c89a52'),
  gi('carrier_short', 'Short villager', 'standard', 'cowlick', '#8a3a22'),
  // the lead harvester
  wear(base({ name: 'farmer', label: 'Lead harvester', size: 'thin', head: 'potato', outfit: 'factory', outfitPal: { a: WORKBLUE, b: '#2f4a72', c: BROWN } }), 'elderGrey', { col: '#d0ccd4', hat: 'slouch', hatCol: '#3a3430' }),
  wear(base({ name: 'boy', label: 'The green boy', form: 'kid', outfit: 'newsboy', outfitPal: { a: '#8a7a5a', b: '#efe6d2', c: '#3f5f8f' } }), 'bowlCut', { col: '#6a4422' }),
  // THE LANDOWNER: Richard de Calne (fat), leather tanker cap with goggles
  withGear(base({ name: 'sergeant', label: 'Richard de Calne, landowner', size: 'fat', outfit: 'ww2Soldier', outfitPal: { a: OLIVED, b: KHAKI, c: '#3a2a1e' } }), 'buzz', { col: '#2a2420', helmet: 'pilot' }),
  // the sonic and radio specialists (no helmets: they work inside)
  wear(base({ name: 'sound_op', label: 'Sound operator', size: 'standard', outfit: 'ww2Soldier' }), 'slickBack', { col: '#2a2420' }),
  wear(base({ name: 'radio_op', label: 'Radio operator', size: 'thin', outfit: 'ww2Soldier', outfitPal: { a: OLIVE, b: KHAKI, c: '#2a2420' } }), 'pompadour', { col: '#c8a060' }),
  // the chronicler
  wear(base({ name: 'spy', label: 'William of Newburgh, chronicler', size: 'thin', outfit: 'trench' }), 'slickBack', { col: '#1e1a1a', hat: 'fedora', hatCol: '#3a3532' }),
  wear(base({ name: 'waitress', label: 'Agnes, the green girl', form: 'lady', outfit: 'waitress', outfitPal: { a: '#e8dcc4', b: '#ffffff', c: NAVY } }), 'lowBun', { col: '#4a2e22' }),
  // the priest who baptises them
  wear(base({ name: 'interpreter', label: 'The priest', size: 'standard', outfit: 'ww1', outfitPal: { a: FIELDGREY, b: '#4a4e4a', c: '#9a9c9a' } }), 'slickBack', { col: '#c8b48a', hat: 'police', hatCol: FIELDGREY }),
  // today: the attic
  wear(base({ name: 'grandchild', label: 'Grandchild (today)', form: 'kid', outfit: 'hoodie', outfitPal: { a: '#3f8fb0', b: '#ffffff', c: '#f2a23a' } }), 'pigtails', { col: '#5a3320' }),
  wear(base({ name: 'old_lou', label: 'Lou at 75 (today)', size: 'thin', head: 'potato', outfit: 'grandpa' }), 'elderGrey', { col: '#e4e2e8' }),
];
