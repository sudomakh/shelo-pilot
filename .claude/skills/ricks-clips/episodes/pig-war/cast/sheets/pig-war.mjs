// CAST ep28: farmer=Lyman Cutlar / sergeant=Capt. George Pickett / carrier_tall=Charles Griffin (British) / carrier_stocky=US soldier / carrier_short=settler / spy=settler woman witness.
import { wear } from '../head_wear.mjs';
import { withGear } from '../head_gear.mjs';
const GOLD = '#c9a227', CREAM = '#efe6d2', DEEPRED = '#7a1f24', CHARCOAL = '#3a3532', BROWN = '#6b4a2e', SLATE = '#4a4e57', NAVY = '#22335c', OLIVE = '#5c6238';
const base = spec => ({ form: 'standard', face: 'standard', views: true, sideFarArm: true, ...spec });
export const TITLE = 'Pig War - One Dead Pig (San Juan Island, 1859): the cast';
export const CAST = [
  wear(base({ name: 'carrier_tall', label: 'Charles Griffin, British farm manager', size: 'thin', outfit: 'trench', outfitPal: { a: DEEPRED, b: CHARCOAL, c: GOLD } }), 'slickBack', { col: '#2a2420' }),
  wear(base({ name: 'carrier_stocky', label: 'A US soldier', size: 'fat', outfit: 'ww1', outfitPal: { a: NAVY, b: CHARCOAL, c: GOLD } }), 'sidePart', { col: '#4a3421' }),
  wear(base({ name: 'carrier_short', label: 'An American settler', size: 'standard', outfit: 'trench', outfitPal: { a: BROWN, b: CHARCOAL, c: CREAM } }), 'cowlick', { col: '#1e1a1a' }),
  wear(base({ name: 'farmer', label: 'Lyman Cutlar, farmer', size: 'standard', head: 'potato', outfit: 'grandpa', outfitPal: { a: OLIVE, b: CREAM, c: BROWN } }), 'elderGrey', { col: '#8a8078' }),
  wear(base({ name: 'boy', label: 'A farm boy', form: 'kid', outfit: 'newsboy', outfitPal: { a: '#8a7a5a', b: CREAM, c: CHARCOAL } }), 'bowlCut', { col: '#6a4422' }),
  wear(base({ name: 'sergeant', label: 'Captain George Pickett', size: 'standard', outfit: 'trench', outfitPal: { a: NAVY, b: SLATE, c: GOLD } }), 'slickBack', { col: '#241c16' }),
  wear(base({ name: 'sound_op', label: 'A British officer', size: 'standard', outfit: 'trench', outfitPal: { a: DEEPRED, b: CHARCOAL, c: GOLD } }), 'slickBack', { col: '#2a2420' }),
  wear(base({ name: 'radio_op', label: 'A US officer', size: 'thin', outfit: 'trench', outfitPal: { a: NAVY, b: SLATE, c: GOLD } }), 'pompadour', { col: '#c8a060' }),
  wear(base({ name: 'spy', label: 'A settler woman', form: 'lady', outfit: 'waitress', outfitPal: { a: CREAM, b: OLIVE, c: DEEPRED } }), 'lowBun', { col: '#4a2e22' }),
  wear(base({ name: 'waitress', label: 'A neighbour woman', form: 'lady', outfit: 'waitress', outfitPal: { a: CHARCOAL, b: CREAM, c: DEEPRED } }), 'lowBun', { col: '#2a1c14' }),
  wear(base({ name: 'interpreter', label: 'A magistrate', size: 'standard', outfit: 'trench', outfitPal: { a: '#54483a', b: CHARCOAL, c: GOLD } }), 'slickBack', { col: '#c8b48a' }),
  wear(base({ name: 'grandchild', label: 'A servant girl', form: 'kid', outfit: 'hoodie', outfitPal: { a: '#8a7a5a', b: CREAM, c: DEEPRED } }), 'pigtails', { col: '#5a3320' }),
  wear(base({ name: 'old_lou', label: 'An old settler', size: 'thin', head: 'potato', outfit: 'grandpa', outfitPal: { a: CHARCOAL, b: SLATE, c: BROWN } }), 'elderGrey', { col: '#e4e2e8' }),
];
