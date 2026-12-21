// CAST ep27: spy=Mary Toft / farmer=John Howard / sergeant=king's surgeon / carrier_tall=sceptical royal doctor / carrier_stocky=porter / carrier_short=neighbour.
import { wear } from '../head_wear.mjs';
import { withGear } from '../head_gear.mjs';
const GOLD = '#c9a227', CREAM = '#efe6d2', DEEPRED = '#7a1f24', CHARCOAL = '#3a3532', BROWN = '#6b4a2e', SLATE = '#4a4e57', SAGE = '#7d8b6a';
const base = spec => ({ form: 'standard', face: 'standard', views: true, sideFarArm: true, ...spec });
export const TITLE = 'Mary Toft - Seventeen Rabbits (Godalming, 1726): the cast';
export const CAST = [
  wear(base({ name: 'carrier_tall', label: 'Sceptical royal doctor', size: 'thin', outfit: 'trench', outfitPal: { a: CHARCOAL, b: SLATE, c: GOLD } }), 'slickBack', { col: '#2a2420' }),
  wear(base({ name: 'carrier_stocky', label: 'A porter', size: 'fat', outfit: 'ww1', outfitPal: { a: BROWN, b: CHARCOAL, c: '#2a2420' } }), 'sidePart', { col: '#4a3421' }),
  wear(base({ name: 'carrier_short', label: 'A neighbour', size: 'standard', outfit: 'trench', outfitPal: { a: SAGE, b: CHARCOAL, c: BROWN } }), 'cowlick', { col: '#1e1a1a' }),
  wear(base({ name: 'farmer', label: 'John Howard, surgeon', size: 'thin', head: 'potato', outfit: 'grandpa', outfitPal: { a: DEEPRED, b: CREAM, c: CHARCOAL } }), 'elderGrey', { col: '#d0ccd4' }),
  wear(base({ name: 'boy', label: 'A servant boy', form: 'kid', outfit: 'newsboy', outfitPal: { a: '#8a7a5a', b: CREAM, c: CHARCOAL } }), 'bowlCut', { col: '#6a4422' }),
  wear(base({ name: 'sergeant', label: "The king's surgeon", size: 'fat', outfit: 'trench', outfitPal: { a: '#2e3a5c', b: CHARCOAL, c: GOLD } }), 'slickBack', { col: '#e4e2e8' }),
  wear(base({ name: 'sound_op', label: 'A doctor', size: 'standard', outfit: 'trench', outfitPal: { a: CHARCOAL, b: SLATE, c: BROWN } }), 'slickBack', { col: '#2a2420' }),
  wear(base({ name: 'radio_op', label: 'A doctor', size: 'thin', outfit: 'trench', outfitPal: { a: SLATE, b: CHARCOAL, c: BROWN } }), 'pompadour', { col: '#c8a060' }),
  wear(base({ name: 'spy', label: 'Mary Toft', form: 'lady', outfit: 'waitress', outfitPal: { a: CREAM, b: SAGE, c: DEEPRED } }), 'lowBun', { col: '#4a2e22' }),
  wear(base({ name: 'waitress', label: 'A neighbour woman', form: 'lady', outfit: 'waitress', outfitPal: { a: CHARCOAL, b: CREAM, c: DEEPRED } }), 'lowBun', { col: '#2a1c14' }),
  wear(base({ name: 'interpreter', label: 'A magistrate', size: 'standard', outfit: 'trench', outfitPal: { a: '#54483a', b: CHARCOAL, c: GOLD } }), 'slickBack', { col: '#c8b48a' }),
  wear(base({ name: 'grandchild', label: 'A servant girl', form: 'kid', outfit: 'hoodie', outfitPal: { a: '#8a7a5a', b: CREAM, c: DEEPRED } }), 'pigtails', { col: '#5a3320' }),
  wear(base({ name: 'old_lou', label: 'An old neighbour', size: 'thin', head: 'potato', outfit: 'grandpa', outfitPal: { a: CHARCOAL, b: SLATE, c: BROWN } }), 'elderGrey', { col: '#e4e2e8' }),
];
