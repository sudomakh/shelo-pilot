// CAST of "Cadaver Synod" (Rome, 897). Reuses the locked stickman sheet, re-cast by role.
// sergeant=Pope Stephen VI / farmer=Pope Formosus (the corpse) / spy=the deacon / carrier_*=clergy & guards.
import { wear } from '../head_wear.mjs';
import { withGear } from '../head_gear.mjs';

const GOLD = '#c9a227', CREAM = '#efe6d2', DEEPRED = '#7a1f24', CHARCOAL = '#3a3532', BROWN = '#6b4a2e', SLATE = '#4a4e57';
const base = spec => ({ form: 'standard', face: 'standard', views: true, sideFarArm: true, ...spec });

export const TITLE = 'Cadaver Synod - Why Was a Dead Pope Put on Trial: the cast (Rome, 897)';
export const CAST = [
  // clergy / guards: three body sizes, dark robes
  wear(base({ name: 'carrier_tall', label: 'A cleric', size: 'thin', outfit: 'trench', outfitPal: { a: CHARCOAL, b: SLATE, c: BROWN } }), 'buzz', { col: '#2a2420' }),
  wear(base({ name: 'carrier_stocky', label: 'A guard', size: 'fat', outfit: 'ww1', outfitPal: { a: SLATE, b: CHARCOAL, c: '#2a2420' } }), 'sidePart', { col: '#4a3421' }),
  wear(base({ name: 'carrier_short', label: 'A cleric', size: 'standard', outfit: 'trench', outfitPal: { a: '#54483a', b: CHARCOAL, c: BROWN } }), 'cowlick', { col: '#1e1a1a' }),
  // THE CORPSE: Formosus, grey elder in golden robes
  wear(base({ name: 'farmer', label: 'Pope Formosus, deceased', size: 'thin', head: 'potato', outfit: 'grandpa', outfitPal: { a: GOLD, b: CREAM, c: DEEPRED } }), 'elderGrey', { col: '#d0ccd4' }),
  wear(base({ name: 'boy', label: 'An acolyte', form: 'kid', outfit: 'newsboy', outfitPal: { a: '#8a7a5a', b: CREAM, c: CHARCOAL } }), 'bowlCut', { col: '#6a4422' }),
  // STEPHEN VI: fat, deep red robes
  wear(base({ name: 'sergeant', label: 'Pope Stephen VI', size: 'fat', outfit: 'trench', outfitPal: { a: DEEPRED, b: '#5c171c', c: GOLD } }), 'slickBack', { col: '#2a2420' }),
  wear(base({ name: 'sound_op', label: 'A cleric', size: 'standard', outfit: 'trench', outfitPal: { a: CHARCOAL, b: SLATE, c: BROWN } }), 'slickBack', { col: '#2a2420' }),
  wear(base({ name: 'radio_op', label: 'A cleric', size: 'thin', outfit: 'trench', outfitPal: { a: SLATE, b: CHARCOAL, c: BROWN } }), 'pompadour', { col: '#c8a060' }),
  // THE DEACON who answers for the corpse
  wear(base({ name: 'spy', label: 'The deacon', size: 'thin', outfit: 'trench', outfitPal: { a: CREAM, b: '#d8cbb2', c: GOLD } }), 'slickBack', { col: '#1e1a1a' }),
  wear(base({ name: 'waitress', label: 'A mourner', form: 'lady', outfit: 'waitress', outfitPal: { a: CHARCOAL, b: CREAM, c: DEEPRED } }), 'lowBun', { col: '#4a2e22' }),
  wear(base({ name: 'interpreter', label: 'A bishop', size: 'standard', outfit: 'trench', outfitPal: { a: '#54483a', b: CHARCOAL, c: GOLD } }), 'slickBack', { col: '#c8b48a' }),
  wear(base({ name: 'grandchild', label: 'An acolyte', form: 'kid', outfit: 'hoodie', outfitPal: { a: '#8a7a5a', b: CREAM, c: DEEPRED } }), 'pigtails', { col: '#5a3320' }),
  wear(base({ name: 'old_lou', label: 'An old cleric', size: 'thin', head: 'potato', outfit: 'grandpa', outfitPal: { a: CHARCOAL, b: SLATE, c: BROWN } }), 'elderGrey', { col: '#e4e2e8' }),
];
