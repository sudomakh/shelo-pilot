"""Writes episodes/sodder/film.json. Sodder Children, 4 places:
house (Christmas Eve, smoke) / yard (escape, ladder gone, trucks dead) /
ashes (firefighters, wiring, warning, vertebrae) / billboard (decades, photo).
Cast (same puppets as somerton, new roles): farmer = George Sodder,
waitress = Jennie Sodder, boy + grandchild = the children,
sergeant = fire chief, interpreter = official, spy = the man who warned
George / grown Louis in the photo, old_lou = old George, lou + carriers =
firefighters / diggers.
"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
EP_DIR = os.path.dirname(HERE)
STAGE = os.path.dirname(os.path.dirname(EP_DIR))
EP = os.path.dirname(STAGE)  # ep-sodder
W = json.load(open(os.path.join(EP, 'words.json')))
SEGS = json.load(open(os.path.join(EP, 'line_segs.json')))
k = lambda w: re.sub(r"^[ .,?!\"';:-]+|[ .,?!\"';:-]+$", "", w).lower()


def fr(word, n=1):
    return round([x for x in W if k(x['w']) == word][n - 1]['s'] * 30)


END = round((W[-1]['e'] + 0.9) * 30)
L = {s['line']: round(s['start'] * 30) for s in SEGS}
SPANS = {'house': [0, L[4] - 1], 'yard': [L[4], L[6] - 1],
         'ashes': [L[6], L[10] - 1], 'billboard': [L[10], END - 1]}
print('spans:', SPANS, 'END', END)


def St(at, pos, aim, lens=None, subj='farmer', framing='W', **o):
    if framing == 'W' and lens is None:
        lens = W_LENS
        aim = [aim[0], aim[1], aim[2] + W_LIFT]
    return dict(at=at, pos=pos, aim=aim, lens=lens or 24, subject=subj, framing=framing, **o)


W_LENS, W_LIFT = 40, 0.35
C = dict(dof=0.35)
takes = [
    dict(id='t_house', place='house', stations=[
        St(0, [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='farmer', hold=0.3),
        St(['ashes', 1], [1.8, -0.6, 1.5], [-0.3, 0.5, 1.25], lens=35, framing='M',
           subj='waitress', lead=3, hold=0.3, travel=0.8, **C),
        St(['smoke', 1], [-2.2, 0.8, 1.5], [1.0, 1.8, 1.3], lens=35, framing='M',
           subj='waitress', lead=3, hold=0.2, travel=0.9)], join_out='push'),
    dict(id='t_yard', place='yard', join_in='push', join_in_frames=6, stations=[
        St(['escape', 1], [-1.2, -2.4, 1.4], [1.4, 4.2, 1.3], lens=40, subj='farmer',
           lead=9, hold=0.3),
        St(['ladder', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M',
           subj='farmer', lead=3, hold=0.2, travel=0.9),
        St(['cut', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P',
           subj='waitress', lead=6, hold=0.3, travel=0.8, drift=[0.12, 0.08, 0.0])]),
    dict(id='t_ashes', place='ashes', join_in='push', join_in_frames=6, stations=[
        St(['firefighters', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='sergeant',
           lead=9, hold=0.3),
        St(['wiring', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M',
           subj='interpreter', lead=3, hold=0.2, travel=0.9, **C),
        St(['vertebrae', 1], [3.0, -1.0, 1.8], [0.5, 3.0, 1.2], lens=30, framing='M',
           subj='lou', lead=3, travel=1.0, **C)]),
    dict(id='t_billboard', place='billboard', join_in='push', join_in_frames=4, stations=[
        St(['billboard', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='old_lou',
           lead=9, hold=0.3),
        St(['photo', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M',
           subj='waitress', lead=3, hold=0.2, travel=0.9, **C),
        St(['louis', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P',
           subj='spy', lead=6, hold=0.4, travel=0.8, drift=[0.12, 0.08, 0.0])])]
A = []


def act(who, at, **o):
    if 'place' in o and 'pos' in o and 'move_s' not in o:
        o['move_s'] = 0.01
    A.append(dict(who=who, at=at, **o))


# --- house: Christmas Eve, nine children home, Jennie smells smoke
act('farmer', 0, pos=[-0.4, 0.35, 0], place='house', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('waitress', 0, pos=[2.2, 0.2, 0], place='house', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('boy', 0, pos=[-2.0, 2.0, 0], place='house', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('grandchild', 0, pos=[1.2, 2.2, 0], place='house', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('lou', 0, pos=[3.2, 4.2, 0], place='house', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('farmer', ['burns', 1], face='k:concentrate')
act('waitress', ['ashes', 1], face='k:surprised')
act('boy', ['home', 1], face='k:standard')
act('waitress', ['smoke', 1], face='k:shocked')
act('farmer', ['staircase', 1], pose='m:inspect/A')
# --- yard: escape with four, five never answer, ladder gone, trucks dead
act('farmer', ['escape', 1, -4], pos=[0.0, 1.2, 0], place='yard', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('waitress', ['escape', 1, -4], pos=[0.8, 1.8, 0], place='yard', view='34', dir=-1, pose='m:idle/A', face='k:shocked')
act('boy', ['escape', 1, -4], pos=[-1.5, 4.5, 0], place='yard', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('grandchild', ['escape', 1, -4], pos=[2.0, 3.4, 0], place='yard', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('carrier_tall', ['escape', 1, -4], pos=[3.5, 5.5, 0], place='yard', view='34', dir=-1, pose='m:idle/C', face='k:sleepy')
act('waitress', ['never', 1], face='k:shocked')
act('farmer', ['ladder', 1], pose='m:inspect/A')
act('farmer', ['trucks', 1], pose='m:walk/A')
act('waitress', ['cut', 1], face='k:surprised')
# --- ashes: firefighters, no bones, wiring, the warning, vertebrae
act('sergeant', ['firefighters', 1, -4], pos=[0.8, 1.8, 0], place='ashes', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('farmer', ['firefighters', 1, -4], pos=[0.0, 1.2, 0], place='ashes', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('interpreter', ['firefighters', 1, -4], pos=[2.0, 3.4, 0], place='ashes', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('spy', ['firefighters', 1, -4], pos=[3.5, 5.5, 0], place='ashes', view='34', dir=-1, pose='m:idle/C', face='k:slyWink')
act('lou', ['firefighters', 1, -4], pos=[-1.5, 4.5, 0], place='ashes', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('sergeant', ['bones', 1], pose='m:inspect/A')
act('interpreter', ['wiring', 1], pose='m:whisper/A', face='k:slyWink')
act('spy', ['warns', 1], pose='m:walk/A', face='k:slyWink')
act('lou', ['vertebrae', 1], face='k:surprised')
act('farmer', ['burned', 1], face='k:think')
# --- billboard: five faces for decades, then the photo of Louis
act('old_lou', ['billboard', 1, -4], pos=[0.0, 1.2, 0], place='billboard', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('waitress', ['billboard', 1, -4], pos=[0.8, 1.8, 0], place='billboard', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('boy', ['billboard', 1, -4], pos=[-1.5, 4.5, 0], place='billboard', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('grandchild', ['billboard', 1, -4], pos=[2.0, 3.4, 0], place='billboard', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('spy', ['billboard', 1, -4], pos=[3.5, 5.5, 0], place='billboard', view='34', dir=-1, pose='m:idle/C', face='k:standard')
act('old_lou', ['faces', 1], face='k:think')
act('waitress', ['photo', 1], face='k:shocked')
act('spy', ['louis', 1], face='k:concentrate')

SUBJ = {'A house burns': 'farmer', 'It is nineteen forty-five': 'farmer',
        'Nine children are home': 'boy', 'At half past one': 'waitress',
        'The staircase is already': 'farmer', 'George and Jennie escape': 'farmer',
        'Five never answer': 'waitress', 'The ladder is gone': 'farmer',
        'Both trucks refuse': 'farmer', 'The phone line is cut': 'waitress',
        'Firefighters arrive': 'sergeant', 'They find no bones': 'sergeant',
        'Officials blame': 'interpreter', 'Months earlier': 'spy',
        'In nineteen forty-nine': 'lou', 'For decades': 'old_lou',
        'In nineteen sixty-seven': 'waitress'}
sents, i = [], 0
for raw in open(os.path.join(EP, 'script.txt'), encoding='utf-8'):
    line = raw.strip()
    if not line:
        continue
    for frag in re.split(r'(?<=[.!?])\s+', line):
        nw = len(frag.split())
        if nw:
            who = next((v for k2, v in SUBJ.items() if frag.startswith(k2)), 'farmer')
            sents.append(dict(text=frag.strip(), words=[i, i + nw - 1], subject=who))
            i += nw
assert i == len(W), (i, len(W))

places = {
    'house': dict(set='ghost', zone='field', light='day', backdrop=40,
                  events=dict(burns=fr('burns', 1)), post=dict(dust=0.2)),
    'yard': dict(set='ghost', zone='village', light='day', backdrop=40,
                 events=dict(ladder=fr('ladder', 1)), post=dict(dust=0.2)),
    'ashes': dict(set='ghost', zone='greenland', light='day', backdrop=40,
                  events=dict(bones=fr('bones', 1)), post=dict(dust=0.2)),
    'billboard': dict(set='ghost', zone='cottage', light='day', backdrop=40,
                      events=dict(photo=fr('photo', 1)), post=dict(dust=0.2)),
}
film = dict(title='THE SODDER CHILDREN — FIVE FACES ON A BILLBOARD', fps=30, size=[1080, 1920],
            end=END, kit3d=True, words='voice/words.json',
            puppet_pkg=['cast', '../../templates/vector2d_characters/code'],
            post=dict(dof=0),
            camera_idea=dict(
                name='Five faces on a billboard',
                why='The film opens on a house burning on Christmas Eve with five children upstairs — and closes on a photograph of a grown man labelled Louis, twenty-two years later.',
                signature='On "a photo arrives" the camera holds on Jennie as the grown Louis steps into frame.'),
            cast={c: dict(puppet='cast:' + c, height=h, heads_tall=ht) for c, h, ht in
                  (('lou', 1.78, 2.9), ('carrier_tall', 1.9, 3.0), ('carrier_stocky', 1.72, 2.8),
                   ('carrier_short', 1.65, 2.8), ('boy', 1.2, 2.3), ('farmer', 1.7, 2.9),
                   ('sergeant', 1.75, 2.8), ('spy', 1.82, 3.0), ('interpreter', 1.78, 2.9),
                   ('waitress', 1.7, 2.9), ('grandchild', 1.15, 2.3), ('old_lou', 1.68, 2.8))},
            places=places,
            props=dict(basket=dict(pos=[1.3, 4.2, 0]), table=dict(pos=[0, 2, 0]),
                       hay=dict(pos=[0, 4, 0])),
            takes=takes, acts=A, sentences=sents,
            kicks=[dict(at=['burns', 1], amp=0.3)],
            fx=[dict(at=['burns', 1], kind='glint', pos=[-0.4, 0.35, 1.2]),
                dict(at=['warns', 1], kind='spark', pos=[0.0, 1.2, 1.8]),
                dict(at=['louis', 1], kind='glint', pos=[0.5, 3.0, 1.6])],
            moods=[dict(at=['burns', 1], look='warm_gold'),
                   dict(at=['escape', 1], look='warm_up'),
                   dict(at=['bones', 1], look='warm_up'),
                   dict(at=['billboard', 1], look='cold_blue'),
                   dict(at=['photo', 1], look='cold_blue')],
            camera_standard='fortress',
            camera_life=dict(rest_mult=3.0, push=0.0022),
            joins=[dict(take='t_yard', kind='dissolve', frames=6,
                        why='house to yard: the escape'),
                   dict(take='t_ashes', kind='dissolve', frames=6,
                        why='yard to ashes: seven hours later'),
                   dict(take='t_billboard', kind='dissolve', frames=4,
                        why='ashes to billboard: decades of searching')],
            tween=dict(ones=True, face_frames=0, move_blend=6),
            motion_polish=dict(enabled=True, head_follow=0.14, hand_follow=0.08,
                               breath=0.55, breath_rate=2.15, auto_blink=True))
film['variants'] = dict(enrich=dict(post=dict(ao=1.5, ao_r1=.5, ao_r2=3.0, shadow_follow=55,
                                              env=.2), set_detail=True))
out = os.path.join(EP_DIR, 'film.json')
os.makedirs(os.path.dirname(out), exist_ok=True)
json.dump(film, open(out, 'w'), indent=1, ensure_ascii=False)


def station_frame(st):
    at = st['at']
    f = at if isinstance(at, int) else fr(at[0], at[1]) + (at[2] if len(at) > 2 else 0)
    return f - st.get('lead', 0)


print('film.json written: end', END, 'frames,', len(takes), 'takes,',
      sum(len(t['stations']) for t in takes), 'stations,', len(A), 'acts,',
      len(sents), 'sentences')
print('take starts:', [(t['id'], station_frame(t['stations'][0])) for t in takes])
print('spans for make_places.py:', SPANS)
