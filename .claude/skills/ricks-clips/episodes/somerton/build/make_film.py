"""Writes episodes/somerton/film.json (STAGED — not yet in the gh-pilot repo).
Somerton Man, 4 places: beach (discovery) / station (police search) /
study (the scrap, the book, the code) / lab (poison, then the 2022 DNA name).
Film END 1410 frames (46.10 s VO + 0.9 s tail). Cast (same puppets as tarrare,
new roles): spy = the Somerton Man, sergeant = the Adelaide detective,
waitress = a witness on the beach / police clerk, farmer = the man who found
the Rubaiyat in his car, interpreter = the pathologist, boy = a young
constable, lou = the 2022 scientist, carriers = police / lab staff.
"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))          # .../somerton/build
EP_DIR = os.path.dirname(HERE)                             # .../somerton (staged episode)
STAGE = os.path.dirname(os.path.dirname(EP_DIR))           # .../staging
EP = os.path.dirname(STAGE)  # ep-somerton (VO + words live here)
W = json.load(open(os.path.join(EP, 'words.json')))
SEGS = json.load(open(os.path.join(EP, 'line_segs.json')))
k = lambda w: re.sub(r"^[ .,?!\"';:-]+|[ .,?!\"';:-]+$", "", w).lower()


def fr(word, n=1):
    return round([x for x in W if k(x['w']) == word][n - 1]['s'] * 30)


END = round((W[-1]['e'] + 0.9) * 30)
# take spans from line starts: beach L1-L3, station L4-L5, study L6-L9, lab L10-L11
L = {s['line']: round(s['start'] * 30) for s in SEGS}
SPANS = {'beach': [0, L[4] - 1], 'station': [L[4], L[6] - 1],
         'study': [L[6], L[10] - 1], 'lab': [L[10], END - 1]}
print('spans:', SPANS, 'END', END)


def St(at, pos, aim, lens=None, subj='sergeant', framing='W', **o):
    if framing == 'W' and lens is None:
        lens = W_LENS
        aim = [aim[0], aim[1], aim[2] + W_LIFT]
    return dict(at=at, pos=pos, aim=aim, lens=lens or 24, subject=subj, framing=framing, **o)


W_LENS, W_LIFT = 40, 0.35
C = dict(dof=0.35)
takes = [
    dict(id='t_beach', place='beach', stations=[
        St(0, [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='spy', hold=0.3),
        St(['pocket', 1], [1.8, -0.6, 1.5], [-0.3, 0.5, 1.25], lens=35, framing='M',
           subj='waitress', lead=3, hold=0.3, travel=0.8, **C),
        St(['label', 1], [-2.2, 0.8, 1.5], [1.0, 1.8, 1.3], lens=35, framing='M',
           subj='farmer', lead=3, hold=0.2, travel=0.9)], join_out='push'),
    dict(id='t_station', place='station', join_in='push', join_in_frames=6, stations=[
        St(['wallet', 1], [-1.2, -2.4, 1.4], [1.4, 4.2, 1.3], lens=40, subj='sergeant',
           lead=9, hold=0.3),
        St(['fingerprints', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M',
           subj='spy', lead=3, hold=0.2, travel=0.9),
        St(['matches', 1], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P',
           subj='spy', lead=6, hold=0.3, travel=0.8, drift=[0.12, 0.08, 0.0])]),
    dict(id='t_study', place='study', join_in='push', join_in_frames=6, stations=[
        St(['scrap', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='sergeant',
           lead=9, hold=0.3),
        St(['shud', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M',
           subj='spy', lead=3, hold=0.2, travel=0.9, **C),
        St(['letters', 1], [3.0, -1.0, 1.8], [0.5, 3.0, 1.2], lens=30, framing='M',
           subj='spy', lead=3, travel=1.0, **C)]),
    dict(id='t_lab', place='lab', join_in='push', join_in_frames=4, stations=[
        St(['poison', 1], [-1.2, -1.6, 1.7], [1.2, 3.8, 1.3], lens=40, subj='carrier_tall',
           lead=9, hold=0.3),
        St(['mask', 1], [2.5, 0.5, 1.5], [0.5, 3.0, 1.2], lens=30, framing='M',
           subj='spy', lead=3, hold=0.2, travel=0.9, **C),
        St(['code', 2], [-3.0, -3.0, 2.5], [0.5, 4.5, 1.0], lens=24, framing='P',
           subj='sergeant', lead=6, hold=0.4, travel=0.8, drift=[0.12, 0.08, 0.0])])]
A = []


def act(who, at, **o):
    if 'place' in o and 'pos' in o and 'move_s' not in o:
        o['move_s'] = 0.01
    A.append(dict(who=who, at=at, **o))


# --- beach: the body on the sand at dawn — a man with no name
act('spy', 0, pos=[-0.4, 0.35, 0], place='beach', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('waitress', 0, pos=[2.2, 0.2, 0], place='beach', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('boy', 0, pos=[-2.0, 2.0, 0], place='beach', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('farmer', 0, pos=[1.2, 2.2, 0], place='beach', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('lou', 0, pos=[3.2, 4.2, 0], place='beach', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('spy', ['pocket', 1], face='k:concentrate')          # two words torn from a poetry book
act('waitress', ['adelaide', 1], face='k:surprised')     # Adelaide, and nobody knows his name
act('farmer', ['label', 1], pose='m:inspect/A')          # every label is cut from his clothes
act('boy', ['comb', 1], face='k:shocked')                # a bus ticket, a train ticket, a comb
act('lou', ['suit', 1], face='k:surprised')              # he wears a smart suit
# --- station: the police search the world for his fingerprints
act('spy', ['wallet', 1, -4], pos=[0.0, 1.2, 0], place='station', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('sergeant', ['wallet', 1, -4], pos=[0.8, 1.8, 0], place='station', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('interpreter', ['wallet', 1, -4], pos=[3.5, 5.5, 0], place='station', view='34', dir=-1, pose='m:idle/C', face='k:sleepy')
act('carrier_short', ['wallet', 1, -4], pos=[-1.5, 4.5, 0], place='station', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('waitress', ['wallet', 1, -4], pos=[2.0, 3.4, 0], place='station', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('sergeant', ['fingerprints', 1], pose='m:inspect/A')  # nothing matches
act('spy', ['matches', 1], pose='m:inspect/A')
act('waitress', ['ticket', 1], face='k:shocked')
act('interpreter', ['police', 1], face='k:surprised')
# --- study: the scrap, the book in the parked car, the code
act('sergeant', ['scrap', 1, -4], pos=[0.8, 1.8, 0], place='study', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('spy', ['scrap', 1, -4], pos=[0.0, 1.2, 0], place='study', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('carrier_tall', ['scrap', 1, -4], pos=[2.0, 3.4, 0], place='study', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('carrier_stocky', ['scrap', 1, -4], pos=[3.5, 5.5, 0], place='study', view='34', dir=-1, pose='m:idle/C', face='k:sleepy')
act('lou', ['scrap', 1, -4], pos=[-1.5, 4.5, 0], place='study', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('sergeant', ['scrap', 1], pose='m:inspect/A')         # months later, they find a scrap
act('spy', ['shud', 1], pose='m:whisper/A', face='k:slyWink')  # it reads Tamám Shud
act('carrier_tall', ['car', 1], pose='m:walk/A')          # the book turns up in a parked car
act('lou', ['letters', 1], face='k:surprised')            # five lines of letters
# --- lab: poison, then DNA from the death mask names him
act('carrier_tall', ['poison', 1, -4], pos=[2.0, 3.4, 0], place='lab', view='34', dir=-1, pose='m:idle/A', face='k:skeptical')
act('carrier_stocky', ['poison', 1, -4], pos=[3.5, 5.5, 0], place='lab', view='34', dir=-1, pose='m:idle/C', face='k:sleepy')
act('carrier_short', ['poison', 1, -4], pos=[-1.5, 4.5, 0], place='lab', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('spy', ['poison', 1, -4], pos=[0.0, 1.2, 0], place='lab', view='34', dir=1, pose='m:idle/B', face='k:concentrate')
act('sergeant', ['poison', 1, -4], pos=[0.8, 1.8, 0], place='lab', view='34', dir=-1, pose='m:idle/A', face='k:standard')
act('boy', ['poison', 1, -4], pos=[-2.5, 1.2, 0], place='lab', view='34', dir=1, pose='m:idle/A', face='k:standard')
act('carrier_tall', ['poison', 1], pose='m:inspect/A')    # the doctors say poison
act('spy', ['mask', 1], face='k:shocked')                 # DNA from his death mask names him
act('carrier_stocky', ['webb', 1], pose='m:walk/A')       # Carl Webb
act('sergeant', ['returns', 1], face='k:think')           # the name returns
act('spy', ['does', 1], face='k:concentrate')             # the code never does

SUBJ = {'A man lies dead': 'spy', 'It is the summer': 'spy', 'He wears a smart suit': 'spy',
        'Every label is cut': 'farmer', 'No wallet': 'sergeant', 'No ID': 'sergeant',
        'Just a bus ticket': 'waitress', 'The police search': 'sergeant',
        'Months later': 'sergeant', 'It reads': 'spy', 'It means': 'spy',
        'The book turns up': 'carrier_tall', 'Five lines of letters': 'spy',
        'The second line crossed out': 'spy', 'Seventy years of trying': 'sergeant',
        'The doctors say poison': 'interpreter', 'In twenty twenty-two': 'lou',
        'The name returns': 'sergeant', 'The code never does': 'spy'}
sents, i = [], 0
for raw in open(os.path.join(EP, 'script.txt'), encoding='utf-8'):
    line = raw.strip()
    if not line:
        continue
    for frag in re.split(r'(?<=[.!?])\s+', line):
        nw = len(frag.split())
        if nw:
            who = next((v for k2, v in SUBJ.items() if frag.startswith(k2)), 'spy')
            sents.append(dict(text=frag.strip(), words=[i, i + nw - 1], subject=who))
            i += nw
assert i == len(W), (i, len(W))

places = {
    'beach': dict(set='ghost', zone='field', light='day', backdrop=40,
                  events=dict(pocket=fr('pocket', 1)), post=dict(dust=0.2)),
    'station': dict(set='ghost', zone='village', light='day', backdrop=40,
                    events=dict(fingerprints=fr('fingerprints', 1)), post=dict(dust=0.2)),
    'study': dict(set='ghost', zone='greenland', light='day', backdrop=40,
                  events=dict(code=fr('code', 1)), post=dict(dust=0.2)),
    'lab': dict(set='ghost', zone='cottage', light='day', backdrop=40,
                events=dict(mask=fr('mask', 1)), post=dict(dust=0.2)),
}
film = dict(title='THE SOMERTON MAN — THE BODY WITH NO NAME', fps=30, size=[1080, 1920],
            end=END, kit3d=True, words='voice/words.json',
            puppet_pkg=['cast', '../../templates/vector2d_characters/code'],
            post=dict(dof=0),
            camera_idea=dict(
                name='The body with no name',
                why='The film opens on a dead man on a beach with two stolen words in his pocket — and closes on the name returning seventy-four years later, while the code never comes back.',
                signature='On "It reads Tamám Shud" the camera holds on the Somerton Man as the scrap is lifted from his pocket.'),
            cast={c: dict(puppet='cast:' + c, height=h, heads_tall=ht) for c, h, ht in
                  (('lou', 1.78, 2.9), ('carrier_tall', 1.9, 3.0), ('carrier_stocky', 1.72, 2.8),
                   ('carrier_short', 1.65, 2.8), ('boy', 1.2, 2.3), ('farmer', 1.7, 2.9),
                   ('sergeant', 1.75, 2.8), ('spy', 1.82, 3.0), ('interpreter', 1.78, 2.9),
                   ('waitress', 1.7, 2.9))},
            places=places,
            props=dict(basket=dict(pos=[1.3, 4.2, 0]), table=dict(pos=[0, 2, 0]),
                       hay=dict(pos=[0, 4, 0])),
            takes=takes, acts=A, sentences=sents,
            kicks=[dict(at=['pocket', 1], amp=0.3)],
            fx=[dict(at=['pocket', 1], kind='glint', pos=[-0.4, 0.35, 1.2]),
                dict(at=['shud', 1], kind='spark', pos=[0.0, 1.2, 1.8]),
                dict(at=['does', 1], kind='glint', pos=[0.5, 3.0, 1.6])],
            moods=[dict(at=['pocket', 1], look='warm_gold'),
                   dict(at=['scrap', 1], look='warm_up'),
                   dict(at=['code', 1], look='warm_up'),
                   dict(at=['poison', 1], look='cold_blue'),
                   dict(at=['mask', 1], look='cold_blue')],
            camera_standard='fortress',
            camera_life=dict(rest_mult=3.0, push=0.0022),
            joins=[dict(take='t_station', kind='dissolve', frames=6,
                        why='beach to station: the police search for a name'),
                   dict(take='t_study', kind='dissolve', frames=6,
                        why='station to study: the scrap and the book'),
                   dict(take='t_lab', kind='dissolve', frames=4,
                        why='study to lab: poison, then DNA')],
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
