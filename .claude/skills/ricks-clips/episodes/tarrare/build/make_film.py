"""Writes episodes/tarrare/film.json. Adapted from maxheadroom/build/make_film.py.
Positions are plan metres per place (each place has its own origin).
Every character carries "place" so it shows only in its own place (film_plan.py passes it to film.js).
Cast (same puppets as maxheadroom, new roles): spy = Tarrare,
sergeant = general Alexandre de Beauharnais / surgeon-major Courville,
farmer = the travelling charlatan, waitress = a Paris spectator / hospital nurse,
boy = a young soldier, lou/carriers/interpreter = soldiers, surgeons, Prussians.
"""
import json, os, re
EP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = json.load(open(os.path.join(EP, 'voice', 'words.json')))
k = lambda w: re.sub(r"^[ .,?!\"';:-]+|[ .,?!\"';:-]+$", "", w).lower()
def fr(word, n=1): return round([x for x in W if k(x['w']) == word][n - 1]['s'] * 30)
END = round((W[-1]['e'] + 0.9) * 30)
def St(at, pos, aim, lens=None, subj='sergeant', framing='W', **o):
    if framing == 'W' and lens is None: lens = W_LENS; aim = [aim[0], aim[1], aim[2] + W_LIFT]
    return dict(at=at, pos=pos, aim=aim, lens=lens or 24, subject=subj, framing=framing, **o)
W_LENS, W_LIFT = 40, 0.35
C = dict(dof=0.35)   # close-ups only
takes = [
 dict(id='t_paris', place='paris', stations=[
   St(0, [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='spy', hold=0.3),
   St(['swallows', 1], [1.8, -0.6, 1.5], [-0.3, 0.5, 1.25], lens=35, framing='M', subj='waitress', lead=3, hold=0.3, travel=0.8, **C),
   St(['parents', 1], [-2.2, 0.8, 1.5], [1.0, 1.8, 1.3], lens=35, framing='M', subj='farmer', lead=3, hold=0.2, travel=0.9)], join_out='push'),
 dict(id='t_hospital', place='hospital', join_in='push', join_in_frames=6, stations=[
   St(['army', 1], [-1.2, -2.4, 1.4], [1.4, 4.2, 1.3], lens=40, subj='sergeant', lead=9, hold=0.3),
   St(['hospital', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='spy', lead=3, hold=0.2, travel=0.9),
   St(['cat', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P', subj='spy', lead=6, hold=0.3, travel=0.8, drift=[0.12, 0.08, 0.0])]),
 dict(id='t_camp', place='camp', join_in='push', join_in_frames=6, stations=[
   St(['general', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='sergeant', lead=9, hold=0.3),
   St(['message', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='spy', lead=3, hold=0.2, travel=0.9, **C),
   St(['crosses', 1], [3.0, -1.0, 1.8], [0.5, 3.0, 1.2], lens=30, framing='M', subj='spy', lead=3, travel=1.0, **C)]),
 dict(id='t_prison', place='prison', join_in='push', join_in_frames=4, stations=[
   St(['prussians', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='carrier_tall', lead=9, hold=0.3),
   St(['execution', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='spy', lead=3, hold=0.2, travel=0.9, **C),
   St(['dies', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P', subj='sergeant', lead=6, hold=0.4, travel=0.8, drift=[0.12, 0.08, 0.0])])]
A = []
def act(who, at, **o):
    if 'place' in o and 'pos' in o and 'move_s' not in o: o['move_s'] = 0.01
    A.append(dict(who=who, at=at, **o))
WALK = 1.1
def go(who, at, to, frm, speed=WALK, pose='m:walk/A', then=None, **o):
    import math as _m; d = _m.dist(frm[:2], to[:2]); s_ = round(max(.3, d / speed), 2)
    act(who, at, pos=to, move_s=s_, linear=True, pose=pose, **o)
    f0 = at if isinstance(at, int) else fr(at[0], at[1]) + (at[2] if len(at) > 2 else 0)
    if then: act(who, f0 + int(s_ * 30) + 1, pose=then)
    return s_
# --- paris: the street performer — Tarrare swallows stones and eels for coins
act('spy', 0, pos=[-0.4, 0.35, 0], place='paris', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('farmer', 0, pos=[1.2, 2.2, 0], place='paris', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('waitress', 0, pos=[2.2, 0.2, 0], place='paris', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('boy', 0, pos=[-2.0, 2.0, 0], place='paris', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('lou', 0, pos=[3.2, 4.2, 0], place='paris', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('spy', ['box', 1], face='k:concentrate')                 # a man swallows a wooden box with a secret inside
act('waitress', ['paris', 1], face='k:surprised')            # Paris pays to watch him swallow stones and eels
act('farmer', ['stones', 1], pose='m:inspect/A')
act('boy', ['bullock', 1], face='k:shocked')                 # he eats a quarter of a bullock a day
act('lou', ['parents', 1], face='k:surprised')               # his parents throw him out
# --- hospital (Soultz): the surgeons test him — four rations, a meal for fifteen
act('spy', ['army', 1, -4], pos=[0.0, 1.2, 0], place='hospital', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('sergeant', ['army', 1, -4], pos=[0.8, 1.8, 0], place='hospital', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('interpreter', ['army', 1, -4], pos=[3.5, 5.5, 0], place='hospital', view='34', dir=-1, pose='m:idle/C', face='k:sleepy')
act('carrier_short', ['army', 1, -4], pos=[-1.5, 4.5, 0], place='hospital', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('waitress', ['army', 1, -4], pos=[2.0, 3.4, 0], place='hospital', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('sergeant', ['fifteen', 1], pose='m:inspect/A')          # then a meal meant for fifteen men
act('spy', ['cat', 1], pose='m:inspect/A')                   # he eats a live cat. A snake. A puppy.
act('waitress', ['eel', 1], face='k:shocked')                # he swallows an eel whole
act('interpreter', ['hospital', 1], face='k:surprised')
# --- camp: the general's idea — a courier no enemy can search
act('sergeant', ['general', 1, -4], pos=[0.8, 1.8, 0], place='camp', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('spy', ['general', 1, -4], pos=[0.0, 1.2, 0], place='camp', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('carrier_tall', ['general', 1, -4], pos=[2.0, 3.4, 0], place='camp', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('carrier_stocky', ['general', 1, -4], pos=[3.5, 5.5, 0], place='camp', view='34', dir=-1, pose='m:idle/C', face='k:sleepy')
act('lou', ['general', 1, -4], pos=[-1.5, 4.5, 0], place='camp', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('sergeant', ['general', 1], pose='m:inspect/A')          # a general gets an idea
act('spy', ['message', 1], pose='m:whisper/A', face='k:slyWink')  # Tarrare swallows the message
act('carrier_tall', ['crosses', 1], pose='m:walk/A')         # he crosses into Prussia
act('lou', ['german', 1], face='k:surprised')                # he cannot speak a word of German
# --- prison: caught — beaten, a fake execution, sent back empty
act('carrier_tall', ['prussians', 1, -4], pos=[2.0, 3.4, 0], place='prison', view='34', dir=-1, pose='m:idle/A', face='k:skeptical')
act('carrier_stocky', ['prussians', 1, -4], pos=[3.5, 5.5, 0], place='prison', view='34', dir=-1, pose='m:idle/C', face='k:sleepy')
act('carrier_short', ['prussians', 1, -4], pos=[-1.5, 4.5, 0], place='prison', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('spy', ['prussians', 1, -4], pos=[0.0, 1.2, 0], place='prison', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('sergeant', ['prussians', 1, -4], pos=[0.8, 1.8, 0], place='prison', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('boy', ['prussians', 1, -4], pos=[-2.5, 1.2, 0], place='prison', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('carrier_tall', ['prussians', 1], pose='m:inspect/A')    # the Prussians beat him
act('spy', ['execution', 1], face='k:shocked')               # stage a fake execution
act('carrier_stocky', ['back', 1], pose='m:walk/A')          # then send him back, empty
act('sergeant', ['dies', 1], face='k:think')                 # four years later he dies in Versailles
act('spy', ['hungry', 1], face='k:concentrate')              # twenty-six — still hungry
sents, i = [], 0
for raw in open(os.path.join(EP, 'voice', 'script.txt'), encoding='utf-8'):
    line = raw.strip()
    if not line: continue
    for frag in re.split(r'(?<=[.!?])\s+', line):
        nw = len(frag.split())
        if nw:
            L = frag.lower()
            who = 'spy' if 'wooden box' in L or 'starving' in L or 'bullock' in L or 'live cat' in L or 'swallows the message' in L or 'crosses into' in L or 'cannot speak' in L or 'dies in versailles' in L or 'gutters' in L else 'farmer' if 'parents throw' in L else 'waitress' if 'paris pays' in L else 'sergeant' if 'army signs' in L or 'hospital he gets' in L or 'general gets' in L or 'army gives up' in L else 'carrier_tall' if 'prussians beat' in L else 'spy'
            sents.append(dict(text=frag.strip(), words=[i, i + nw - 1], subject=who)); i += nw
places = {
 'paris': dict(set='ghost', zone='field', light='day', backdrop=40, events=dict(box=fr('box', 1)), post=dict(dust=0.2)),
 'hospital': dict(set='ghost', zone='village', light='day', backdrop=40, events=dict(fifteen=fr('fifteen', 1)), post=dict(dust=0.2)),
 'camp': dict(set='ghost', zone='greenland', light='day', backdrop=40, events=dict(message=fr('message', 1)), post=dict(dust=0.2)),
 'prison': dict(set='ghost', zone='cottage', light='day', backdrop=40, events=dict(execution=fr('execution', 1)), post=dict(dust=0.2)),
}
film = dict(title='TARRARE — THE MAN WHO COULD NEVER STOP EATING', fps=30, size=[1080, 1920], end=END, kit3d=True, words='voice/words.json', puppet_pkg=['cast', '../../templates/vector2d_characters/code'],
  post=dict(dof=0), camera_idea=dict(name='The stomach the army could not feed', why='The film opens on a man swallowing a secret in Paris — and closes on the same hunger still unsatisfied in Versailles, the empire having given up on him.', signature='On "swallows the message" the camera holds on Tarrare as the general hands him the wooden box.'),
  cast={c: dict(puppet='cast:' + c, height=h, heads_tall=ht) for c, h, ht in (('lou', 1.78, 2.9), ('carrier_tall', 1.9, 3.0), ('carrier_stocky', 1.72, 2.8), ('carrier_short', 1.65, 2.8), ('boy', 1.2, 2.3), ('farmer', 1.7, 2.9), ('sergeant', 1.75, 2.8), ('spy', 1.82, 3.0), ('interpreter', 1.78, 2.9), ('waitress', 1.7, 2.9))},
  places=places, props=dict(basket=dict(pos=[1.3, 4.2, 0]), table=dict(pos=[0, 2, 0]), hay=dict(pos=[0, 4, 0])), takes=takes, acts=A, sentences=sents,
  kicks=[dict(at=['swallows', 1], amp=0.3)],
  fx=[dict(at=['box', 1], kind='glint', pos=[-0.4, 0.35, 1.2]), dict(at=['cat', 1], kind='spark', pos=[0.0, 1.2, 1.8]),
      dict(at=['hungry', 1], kind='glint', pos=[0.5, 3.0, 1.6])],
  moods=[dict(at=['box', 1], look='warm_gold'), dict(at=['general', 1], look='warm_up'), dict(at=['cat', 1], look='warm_up'),
         dict(at=['execution', 1], look='cold_blue'), dict(at=['prussians', 1], look='cold_blue')],
  camera_standard='fortress',
  camera_life=dict(rest_mult=3.0, push=0.0022),
  joins=[dict(take='t_hospital', kind='dissolve', frames=6, why='paris to hospital: the army cannot feed him'),
         dict(take='t_camp', kind='dissolve', frames=6, why='hospital to camp: the general gets an idea'),
         dict(take='t_prison', kind='dissolve', frames=4, why='camp to prison: caught by the Prussians')],
  tween=dict(ones=True, face_frames=0, move_blend=6), motion_polish=dict(enabled=True, head_follow=0.14, hand_follow=0.08, breath=0.55, breath_rate=2.15, auto_blink=True))
film['variants'] = dict(enrich=dict(post=dict(ao=1.5, ao_r1=.5, ao_r2=3.0, shadow_follow=55, env=.2), set_detail=True))
json.dump(film, open(os.path.join(EP, 'film.json'), 'w'), indent=1, ensure_ascii=False)
# report take start frames (= place span starts) for make_places.py
def station_frame(st):
    at = st['at']
    f = at if isinstance(at, int) else fr(at[0], at[1]) + (at[2] if len(at) > 2 else 0)
    return f - st.get('lead', 0)
print('film.json written: end', END, 'frames,', len(takes), 'takes,', sum(len(t['stations']) for t in takes), 'stations,', len(A), 'acts')
print('take starts:', [(t['id'], station_frame(t['stations'][0])) for t in takes])
