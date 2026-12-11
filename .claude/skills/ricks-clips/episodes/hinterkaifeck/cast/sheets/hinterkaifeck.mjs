// CAST of "Hinterkaifeck — The Footprints That Never Walk Back" (Bavaria, 1922; the farm at the edge of the woods). Reuses the Ghost Army sheet: same stickmen, re-cast.
//  spy = the Somerton Man / sergeant = the Adelaide detective / waitress = a witness on the beach / police clerk
//  boy = a young constable / farmer = the man who found the Rubaiyat in his car / interpreter = the pathologist
//  lou + carriers = police, lab staff, and the 2022 scientists
// film.json: "puppet_pkg": ["cast", "<skill>/templates/vector2d_characters/code"]. Built ONLY from the locked kit (outfit_lib, head_wear, head_gear, hair_lib).
// PERIOD NOTE 1948 Adelaide: the kit has no period dress; the stickmen are re-cast by role, not by costume —
//  the story reads through the staging (the beach at dawn, the police station, the study with the book, the 2022 lab), never through period uniforms.
// COLOUR: warm beach sand and gold for the discovery, cold lab-blue for the poison and the DNA; the ONE accent of the film is the scrap reading Tamám Shud.
import { wear } from '../head_wear.mjs';
import { withGear } from '../head_gear.mjs';

const OLIVE = '#5f6a3c', OLIVED = '#4a5230', KHAKI = '#b9a77a', BROWN = '#6b4a2e', FIELDGREY = '#6f7470', NAVY = '#2c3a5a', WORKBLUE = '#3f5f8f';
const base = spec => ({ form: 'standard', face: 'standard', views: true, sideFarArm: true, ...spec });
const gi = (name, label, size, hair, hairCol, pal) => withGear(base({ name, label, size, outfit: 'ww2Soldier', outfitPal: pal || { a: OLIVE, b: KHAKI, c: BROWN } }), hair, { col: hairCol, helmet: 'soldier' });

export const TITLE = 'Hinterkaifeck — The Footprints That Never Walk Back: the cast (Bavaria, 1922; the farm at the edge of the woods)';
export const CAST = [
  // CHAR_GA_001 LOU: the 2022 scientist, thin, curly brown hair under the steel helmet.
  gi('lou', 'Lorenz, the neighbour who leads the search', 'thin', 'curlyCrop', '#5a3320'),
  // the three carriers: three body sizes, three hair colours, same uniform
  gi('carrier_tall', 'A neighbour in the search party', 'thin', 'buzz', '#2a2420'),
  gi('carrier_stocky', 'A neighbour in the search party', 'fat', 'sidePart', '#c89a52'),
  gi('carrier_short', 'Cäzilia Gruber, the grandmother', 'standard', 'cowlick', '#8a3a22'),
  // the man who found the Rubaiyat in his car
  wear(base({ name: 'farmer', label: 'Andreas Gruber, the farmer', size: 'thin', head: 'potato', outfit: 'factory', outfitPal: { a: WORKBLUE, b: '#2f4a72', c: BROWN } }), 'elderGrey', { col: '#d0ccd4', hat: 'slouch', hatCol: '#3a3430' }),
  wear(base({ name: 'boy', label: 'Young Cäzilia / Josef Gruber', form: 'kid', outfit: 'newsboy', outfitPal: { a: '#8a7a5a', b: '#efe6d2', c: '#3f5f8f' } }), 'bowlCut', { col: '#6a4422' }),
  // THE DETECTIVE: the Adelaide detective on the case (fat), leather tanker cap with goggles
  withGear(base({ name: 'sergeant', label: 'Lorenz Schlittenbauer, the neighbour', size: 'fat', outfit: 'ww2Soldier', outfitPal: { a: OLIVED, b: KHAKI, c: '#3a2a1e' } }), 'buzz', { col: '#2a2420', helmet: 'pilot' }),
  // the lab staff (no helmets: they work inside)
  wear(base({ name: 'sound_op', label: 'Lab assistant', size: 'standard', outfit: 'ww2Soldier' }), 'slickBack', { col: '#2a2420' }),
  wear(base({ name: 'radio_op', label: 'Records clerk', size: 'thin', outfit: 'ww2Soldier', outfitPal: { a: OLIVE, b: KHAKI, c: '#2a2420' } }), 'pompadour', { col: '#c8a060' }),
  // the Somerton Man himself
  wear(base({ name: 'spy', label: 'The unknown killer in the attic', size: 'thin', outfit: 'trench' }), 'slickBack', { col: '#1e1a1a', hat: 'fedora', hatCol: '#3a3532' }),
  wear(base({ name: 'waitress', label: 'Viktoria Gabriel / the maid Maria', form: 'lady', outfit: 'waitress', outfitPal: { a: '#e8dcc4', b: '#ffffff', c: NAVY } }), 'lowBun', { col: '#4a2e22' }),
  // the pathologist who says poison — and finds none
  wear(base({ name: 'interpreter', label: 'The investigating official', size: 'standard', outfit: 'ww1', outfitPal: { a: FIELDGREY, b: '#4a4e4a', c: '#9a9c9a' } }), 'slickBack', { col: '#c8b48a', hat: 'police', hatCol: FIELDGREY }),
  // today: the lab, 2022
  wear(base({ name: 'grandchild', label: 'Sylvia, the youngest Sodder child', form: 'kid', outfit: 'hoodie', outfitPal: { a: '#3f8fb0', b: '#ffffff', c: '#f2a23a' } }), 'pigtails', { col: '#5a3320' }),
  wear(base({ name: 'old_lou', label: 'Old George Sodder, still searching', size: 'thin', head: 'potato', outfit: 'grandpa' }), 'elderGrey', { col: '#e4e2e8' }),
];
