"""Writes episodes/mincemeat/film.json. 4 places: beach/office/berlin/sicily.
Cast: spy=Captain William Martin (the corpse), farmer=the fisherman,
sergeant=Spanish officer, interpreter=German intelligence officer,
boy=young clerk, lou/carrier_tall/carrier_short=officials and troops,
waitress=townswoman."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
EP_DIR = os.path.dirname(HERE)
EP = '/home/hatch/workspace/tales-in-sticks/ep-mincemeat'
W = json.load(open(os.path.join(EP, 'words.json')))
SEGS = json.load(open(os.path.join(EP, 'line_segs.json')))
k = lambda w: re.sub(r"^[ .,?!\"';:-]+|[ .,?!\"';:-]+$", "", w).lower()
def fr(word, n=1):
    return round([x for x in W if k(x['w']) == word][n - 1]['s'] * 30)
END = round((W[-1]['e'] + 0.9) * 30)
L = {s['line']: round(s['start'] * 30) for s in SEGS}
SPANS = {'beach': [0, 345], 'office': [346, 739], 'berlin': [740, 966], 'sicily': [967, END - 1]}  # = take starts (lead-adjusted)
print('spans:', SPANS, 'END', END)
def St(at, pos, aim, lens=None, subj='spy', framing='W', **o):
    if framing == 'W' and lens is None:
        lens = W_LENS; aim = [aim[0], aim[1], aim[2] + W_LIFT]
    return dict(at=at, pos=pos, aim=aim, lens=lens or 24, subject=subj, framing=framing, **o)
W_LENS, W_LIFT = 40, 0.35
C = dict(dof=0.35)
takes = [
    dict(id='t_beach', place='beach', stations=[
        St(0, [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='spy', hold=0.3),
        St(['fisherman', 1], [1.8, -0.6, 1.5], [-0.3, 0.5, 1.25], lens=35, framing='M', subj='farmer', lead=3, hold=0.3, travel=0.8, **C),
        St(['uniform', 1], [-2.2, 0.8, 1.5], [1.0, 1.8, 1.3], lens=35, framing='M', subj='spy', lead=3, hold=0.2, travel=0.9)], join_out='push'),
    dict(id='t_office', place='office', join_in='push', join_in_frames=6, stations=[
        St(['pockets', 1], [-1.2, -2.4, 1.4], [1.4, 4.2, 1.3], lens=40, subj='sergeant', lead=9, hold=0.3),
        St(['briefcase', 2], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='sergeant', lead=3, hold=0.2, travel=0.9),
        St(['sicily', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P', subj='boy', lead=6, hold=0.3, travel=0.8, drift=[0.12, 0.08, 0.0])]),
    dict(id='t_berlin', place='berlin', join_in='push', join_in_frames=6, stations=[
        St(['spain', 2], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='interpreter', lead=9, hold=0.3),
        St(['berlin', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='interpreter', lead=3, hold=0.2, travel=0.9, **C),
        St(['troops', 1], [3.0, -1.0, 1.8], [0.5, 3.0, 1.2], lens=30, framing='M', subj='lou', lead=3, travel=1.0, **C)]),
    dict(id='t_sicily', place='sicily', join_in='push', join_in_frames=4, stations=[
        St(['land', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='lou', lead=9, hold=0.3),
        St(['never', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M', subj='spy', lead=3, hold=0.2, travel=0.9, **C),
        St(['corpse', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P', subj='farmer', lead=6, hold=0.4, travel=0.8, drift=[0.12, 0.08, 0.0])])]
A = []
def act(who, at, **o):
    if 'place' in o and 'pos' in o and 'move_s' not in o:
        o['move_s'] = 0.01
    A.append(dict(who=who, at=at, **o))
act('spy', 0, pos=[-0.4, 0.35, 0], place='beach', view='34', dir=1, pose='m:idle/C', face='k:standard')
act('farmer', 0, pos=[2.2, 0.2, 0], place='beach', view='34', dir=-1, pose='m:walk/A', face='k:standard')
act('waitress', 0, pos=[-2.0, 2.0, 0], place='beach', view='34', dir=1, pose='m:idle/B', face='k:standard')
act('carrier_short', 0, pos=[1.2, 2.2, 0], place='beach', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('farmer', ['fisherman', 1], pose='m:inspect/A', face='k:surprised')
act('farmer', ['uniform', 1], face='k:think')
act('sergeant', ['pockets', 1, -4], pos=[0.0, 1.2, 0], place='office', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('boy', ['pockets', 1, -4], pos=[0.8, 1.8, 0], place='office', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('farmer', ['pockets', 1, -4], pos=[-1.5, 4.5, 0], place='office', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('carrier_short', ['pockets', 1, -4], pos=[2.0, 3.4, 0], place='office', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('spy', ['pockets', 1, -4], pos=[3.5, 5.5, 0], place='office', view='34', dir=-1, pose='m:idle/C', face='k:standard')
act('sergeant', ['briefcase', 2], pose='m:inspect/A', face='k:shocked')
act('boy', ['sicily', 1], face='k:think')
act('interpreter', ['spain', 2, -4], pos=[0.0, 1.2, 0], place='berlin', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('lou', ['spain', 2, -4], pos=[0.8, 1.8, 0], place='berlin', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('carrier_tall', ['spain', 2, -4], pos=[-1.5, 4.5, 0], place='berlin', view='34', dir=1, pose='m:idle/A', face='k:think')
act('carrier_short', ['spain', 2, -4], pos=[2.0, 3.4, 0], place='berlin', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('spy', ['spain', 2, -4], pos=[3.5, 5.5, 0], place='berlin', view='34', dir=-1, pose='m:idle/C', face='k:slyWink')
act('interpreter', ['berlin', 1], pose='m:inspect/A', face='k:think')
act('lou', ['troops', 1], pose='m:walk/A', face='k:standard')
act('carrier_tall', ['troops', 1], pose='m:walk/A')
act('lou', ['land', 1, -4], pos=[0.0, 1.2, 0], place='sicily', view='34', dir=1, pose='m:walk/A', face='k:standard')
act('carrier_tall', ['land', 1, -4], pos=[0.8, 1.8, 0], place='sicily', view='34', dir=-1, pose='m:walk/A', face='k:standard')
act('farmer', ['land', 1, -4], pos=[-1.5, 4.5, 0], place='sicily', view='34', dir=1, pose='m:idle/A', face='k:think')
act('carrier_short', ['land', 1, -4], pos=[2.0, 3.4, 0], place='sicily', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('spy', ['land', 1, -4], pos=[3.5, 5.5, 0], place='sicily', view='34', dir=-1, pose='m:idle/C', face='k:slyWink')
act('lou', ['unopposed', 1], pose='m:idle/A', face='k:surprised')
act('farmer', ['never', 1], face='k:shocked')
act('spy', ['corpse', 1], pose='m:idle/C', face='k:slyWink')
SUBJ = {'A dead man': 'spy', 'It is 30': 'farmer',
        'His uniform': 'spy', 'His pockets': 'sergeant',
        'Inside the briefcase': 'sergeant', 'They say': 'boy',
        'Sicily, the letters': 'boy', 'Spain quietly': 'interpreter',
        'Berlin believes': 'interpreter', 'Then the Allies': 'lou',
        'William Martin never': 'spy', 'He was Glyndwr': 'farmer'}
sents, i = [], 0
for raw in open(os.path.join(EP, 'script.txt'), encoding='utf-8'):
    line = raw.strip()
    if not line: continue
    for frag in re.split(r'(?<=[.!?])\s+', line):
        nw = len(frag.split())
        if nw:
            who = next((v for k2, v in SUBJ.items() if frag.startswith(k2)), 'spy')
            sents.append(dict(text=frag.strip(), words=[i, i + nw - 1], subject=who)); i += nw
assert i == len(W), (i, len(W))
places = {
    'beach': dict(set='ghost', zone='field', light='day', backdrop=40, events=dict(letters=fr('fisherman', 1)), post=dict(dust=0.2)),
    'office': dict(set='ghost', zone='village', light='day', backdrop=40, events=dict(darkness=fr('briefcase', 2)), post=dict(dust=0.2)),
    'berlin': dict(set='ghost', zone='greenland', light='day', backdrop=40, events=dict(argues=fr('berlin', 1)), post=dict(dust=0.2)),
    'sicily': dict(set='ghost', zone='cottage', light='day', backdrop=40, events=dict(mother=fr('land', 1)), post=dict(dust=0.2)),
}
film = dict(title='OPERATION MINCEMEAT — THE CORPSE THAT FOOLED HITLER', fps=30, size=[1080, 1920],
            end=END, kit3d=True, words='voice/words.json',
            puppet_pkg=['cast', '../../templates/vector2d_characters/code'], post=dict(dof=0),
            camera_idea=dict(name='The corpse that fooled Hitler',
                why='Opens on a dead man handcuffed to a briefcase on a Spanish beach; closes on the homeless Welshman who never existed.',
                signature='On fooled Hitler the camera holds wide on the empty beach.'),
            cast={c: dict(puppet='cast:' + c, height=h, heads_tall=ht) for c, h, ht in
                  (('lou', 1.78, 2.9), ('carrier_tall', 1.9, 3.0), ('carrier_stocky', 1.72, 2.8),
                   ('carrier_short', 1.65, 2.8), ('boy', 1.55, 2.6), ('farmer', 1.7, 2.9),
                   ('sergeant', 1.75, 2.8), ('spy', 1.82, 3.0), ('interpreter', 1.78, 2.9),
                   ('waitress', 1.7, 2.9))},
            places=places,
            props=dict(basket=dict(pos=[1.3, 4.2, 0]), table=dict(pos=[0, 2, 0]), hay=dict(pos=[0, 4, 0])),
            takes=takes, acts=A, sentences=sents,
            kicks=[dict(at=['fisherman', 1], amp=0.3)],
            fx=[dict(at=['fisherman', 1], kind='glint', pos=[-0.4, 0.35, 1.2]),
                dict(at=['berlin', 1], kind='spark', pos=[0.0, 1.2, 1.8]),
                dict(at=['corpse', 1], kind='glint', pos=[0.5, 3.0, 1.6])],
            moods=[dict(at=['fisherman', 1], look='warm_up'), dict(at=['briefcase', 2], look='cold_blue'),
                   dict(at=['berlin', 1], look='warm_up'), dict(at=['land', 1], look='cold_blue'),
                   dict(at=['corpse', 1], look='cold_blue')],
            camera_standard='fortress', camera_life=dict(rest_mult=3.0, push=0.0022),
            joins=[dict(take='t_office', kind='dissolve', frames=6, why='Opens on a dead man handcuffed to a briefcase on a Spanish beach; closes on the homeless Welshman who never existed.'),
                   dict(take='t_berlin', kind='dissolve', frames=6, why='Opens on a dead man handcuffed to a briefcase on a Spanish beach; closes on the homeless Welshman who never existed.'),
                   dict(take='t_sicily', kind='dissolve', frames=4, why='Opens on a dead man handcuffed to a briefcase on a Spanish beach; closes on the homeless Welshman who never existed.')],
            tween=dict(ones=True, face_frames=0, move_blend=6),
            motion_polish=dict(enabled=True, head_follow=0.14, hand_follow=0.08, breath=0.55, breath_rate=2.15, auto_blink=True))
film['variants'] = dict(enrich=dict(post=dict(ao=1.5, ao_r1=.5, ao_r2=3.0, shadow_follow=55, env=.2), set_detail=True))
out = os.path.join(EP_DIR, 'film.json')
json.dump(film, open(out, 'w'), indent=1, ensure_ascii=False)
def station_frame(st):
    at = st['at']
    f = at if isinstance(at, int) else fr(at[0], at[1]) + (at[2] if len(at) > 2 else 0)
    return f - st.get('lead', 0)
print('film.json written: end', END, 'frames,', len(takes), 'takes,', len(A), 'acts,', len(sents), 'sentences')
print('take starts:', [(t['id'], station_frame(t['stations'][0])) for t in takes])
print('spans for make_places.py:', SPANS)
