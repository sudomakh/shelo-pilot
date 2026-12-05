// CAST of "The Tunguska Explosion" (Siberia, 1908/1927). Reuses the Ghost Army sheet: same stickmen, re-cast.
//  farmer = Semyon Semenov, the Vanavara trader (eyewitness) / waitress = Anna Semenova, his wife
//  boy = a young Evenki hunter / sergeant = Leonid Kulik, the expedition leader (1927)
//  spy = the expedition surveyor / interpreter = the Evenki guide who leads Kulik in
//  lou + carriers = forest workers, villagers and expedition members
// film.json: "puppet_pkg": ["cast", "<skill>/templates/vector2d_characters/code"]. Built ONLY from the locked kit (outfit_lib, head_wear, head_gear, hair_lib).
// PERIOD NOTE 1908/1927 Siberia: the kit has no period dress; the stickmen are re-cast by role, not by costume —
//  the story reads through the staging (taiga forest, trading post, flattened forest, expedition camp), never through period uniforms.
// COLOUR: taiga greens and charred browns; the ONE accent of the film is the orange of the fireball against the green forest.
import { wear } from '../head_wear.mjs';
import { withGear } from '../head_gear.mjs';

const OLIVE = '#5f6a3c', OLIVED = '#4a5230', KHAKI = '#b9a77a', BROWN = '#6b4a2e', FIELDGREY = '#6f7470', NAVY = '#2c3a5a', WORKBLUE = '#3f5f8f';
const base = spec => ({ form: 'standard', face: 'standard', views: true, sideFarArm: true, ...spec });
const gi = (name, label, size, hair, hairCol, pal) => withGear(base({ name, label, size, outfit: 'ww2Soldier', outfitPal: pal || { a: OLIVE, b: KHAKI, c: BROWN } }), hair, { col: hairCol, helmet: 'soldier' });

export const TITLE = 'The Tunguska Explosion: the cast (Siberia, 1908/1927)';
export const CAST = [
  // CHAR_GA_001 LOU, the hero: young artist-soldier, thin, curly brown hair under the steel helmet. Signature (polish stage): a paint smear on the helmet + pencil behind the ear.
  gi('lou', 'Lou, expedition member (hero)', 'thin', 'curlyCrop', '#5a3320'),
  // the three carriers: three body sizes, three hair colours, same uniform
  gi('carrier_tall', 'Tall expedition member', 'thin', 'buzz', '#2a2420'),
  gi('carrier_stocky', 'Stocky villager', 'fat', 'sidePart', '#c89a52'),
  gi('carrier_short', 'Short villager', 'standard', 'cowlick', '#8a3a22'),
  // the lead harvester
  wear(base({ name: 'farmer', label: 'Semyon Semenov, the trader', size: 'thin', head: 'potato', outfit: 'factory', outfitPal: { a: WORKBLUE, b: '#2f4a72', c: BROWN } }), 'elderGrey', { col: '#d0ccd4', hat: 'slouch', hatCol: '#3a3430' }),
  wear(base({ name: 'boy', label: 'The young Evenki hunter', form: 'kid', outfit: 'newsboy', outfitPal: { a: '#8a7a5a', b: '#efe6d2', c: '#3f5f8f' } }), 'bowlCut', { col: '#6a4422' }),
  // THE EXPEDITION LEADER: Leonid Kulik (fat), leather tanker cap with goggles
  withGear(base({ name: 'sergeant', label: 'Leonid Kulik, expedition leader', size: 'fat', outfit: 'ww2Soldier', outfitPal: { a: OLIVED, b: KHAKI, c: '#3a2a1e' } }), 'buzz', { col: '#2a2420', helmet: 'pilot' }),
  // the sonic and radio specialists (no helmets: they work inside)
  wear(base({ name: 'sound_op', label: 'Sound operator', size: 'standard', outfit: 'ww2Soldier' }), 'slickBack', { col: '#2a2420' }),
  wear(base({ name: 'radio_op', label: 'Radio operator', size: 'thin', outfit: 'ww2Soldier', outfitPal: { a: OLIVE, b: KHAKI, c: '#2a2420' } }), 'pompadour', { col: '#c8a060' }),
  // the chronicler
  wear(base({ name: 'spy', label: 'The expedition surveyor', size: 'thin', outfit: 'trench' }), 'slickBack', { col: '#1e1a1a', hat: 'fedora', hatCol: '#3a3532' }),
  wear(base({ name: 'waitress', label: 'Anna Semenova, the trader\'s wife', form: 'lady', outfit: 'waitress', outfitPal: { a: '#e8dcc4', b: '#ffffff', c: NAVY } }), 'lowBun', { col: '#4a2e22' }),
  // the Evenki guide who leads Kulik into the forest
  wear(base({ name: 'interpreter', label: 'The Evenki guide', size: 'standard', outfit: 'ww1', outfitPal: { a: FIELDGREY, b: '#4a4e4a', c: '#9a9c9a' } }), 'slickBack', { col: '#c8b48a', hat: 'police', hatCol: FIELDGREY }),
  // today: the attic
  wear(base({ name: 'grandchild', label: 'Grandchild (today)', form: 'kid', outfit: 'hoodie', outfitPal: { a: '#3f8fb0', b: '#ffffff', c: '#f2a23a' } }), 'pigtails', { col: '#5a3320' }),
  wear(base({ name: 'old_lou', label: 'Lou at 75 (today)', size: 'thin', head: 'potato', outfit: 'grandpa' }), 'elderGrey', { col: '#e4e2e8' }),
];
