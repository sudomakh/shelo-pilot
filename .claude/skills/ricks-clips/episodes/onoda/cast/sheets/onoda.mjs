// CAST ep29: spy=hero schoolgirl / waitress=classmate / grandchild=young pupil / carrier_short=teacher / interpreter=doctor / carrier_tall=head teacher.
import { wear } from '../head_wear.mjs';
import { withGear } from '../head_gear.mjs';
const GOLD = '#c9a227', CREAM = '#efe6d2', DEEPRED = '#7a1f24', CHARCOAL = '#3a3532', BROWN = '#6b4a2e', SLATE = '#4a4e57', NAVY = '#22335c', OLIVE = '#5c6238', TEAL = '#1f6f6b', MUSTARD = '#d9a441';
const base = spec => ({ form: 'standard', face: 'standard', views: true, sideFarArm: true, ...spec });
export const TITLE = 'Tanganyika Laughter Epidemic (1962): the cast';
export const CAST = [
  wear(base({ name: 'carrier_tall', label: 'The head teacher', size: 'thin', outfit: 'trench', outfitPal: { a: CHARCOAL, b: SLATE, c: GOLD } }), 'slickBack', { col: '#2a2420' }),
  wear(base({ name: 'carrier_stocky', label: 'A villager', size: 'fat', outfit: 'grandpa', outfitPal: { a: MUSTARD, b: CHARCOAL, c: BROWN } }), 'sidePart', { col: '#1e1a1a' }),
  wear(base({ name: 'carrier_short', label: 'A teacher', size: 'standard', outfit: 'trench', outfitPal: { a: NAVY, b: CHARCOAL, c: CREAM } }), 'cowlick', { col: '#1e1a1a' }),
  wear(base({ name: 'farmer', label: 'A village elder', size: 'standard', head: 'potato', outfit: 'grandpa', outfitPal: { a: OLIVE, b: CREAM, c: BROWN } }), 'elderGrey', { col: '#8a8078' }),
  wear(base({ name: 'boy', label: 'A schoolboy', form: 'kid', outfit: 'newsboy', outfitPal: { a: TEAL, b: CREAM, c: CHARCOAL } }), 'bowlCut', { col: '#1e1a1a' }),
  wear(base({ name: 'sergeant', label: 'A school inspector', size: 'standard', outfit: 'trench', outfitPal: { a: SLATE, b: CHARCOAL, c: GOLD } }), 'slickBack', { col: '#241c16' }),
  wear(base({ name: 'sound_op', label: 'A missionary', size: 'standard', outfit: 'trench', outfitPal: { a: CREAM, b: CHARCOAL, c: DEEPRED } }), 'slickBack', { col: '#2a2420' }),
  wear(base({ name: 'radio_op', label: 'A nurse', size: 'thin', outfit: 'trench', outfitPal: { a: TEAL, b: CREAM, c: GOLD } }), 'pompadour', { col: '#1e1a1a' }),
  wear(base({ name: 'spy', label: 'The first girl who laughed', form: 'lady', outfit: 'waitress', outfitPal: { a: TEAL, b: CREAM, c: MUSTARD } }), 'lowBun', { col: '#1e1a1a' }),
  wear(base({ name: 'waitress', label: 'A classmate catching it', form: 'lady', outfit: 'waitress', outfitPal: { a: MUSTARD, b: CREAM, c: TEAL } }), 'lowBun', { col: '#1e1a1a' }),
  wear(base({ name: 'interpreter', label: 'The doctor', size: 'standard', outfit: 'trench', outfitPal: { a: CREAM, b: SLATE, c: TEAL } }), 'slickBack', { col: '#3a2c1c' }),
  wear(base({ name: 'grandchild', label: 'A young pupil', form: 'kid', outfit: 'hoodie', outfitPal: { a: DEEPRED, b: CREAM, c: MUSTARD } }), 'pigtails', { col: '#1e1a1a' }),
  wear(base({ name: 'old_lou', label: 'An old villager', size: 'thin', head: 'potato', outfit: 'grandpa', outfitPal: { a: CHARCOAL, b: SLATE, c: BROWN } }), 'elderGrey', { col: '#e4e2e8' }),
];
