"""Dictionnaires des autres jeux (Pyramide, Le Vagon, Poker) : tools/games/<jeu>/i18n/<langue>.js

Pour chaque texte français du jeu (tools/i18n/games/keys-<jeu>.json), la traduction vient :
  1. de BLACKOUT si le même texte y existe (tools/i18n/keys.json + <langue>.tsv),
  2. sinon des traductions propres aux jeux (tools/i18n/games/keys.json + games/<langue>.tsv),
  3. sinon de l'anglais, sinon le texte reste en français.
Usage : python3 tools/i18n/build_games.py
"""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(D))
LANGS = ['en', 'de', 'es', 'it', 'pt', 'nl', 'pl', 'ro', 'el', 'cs', 'hu', 'sv', 'bg', 'da', 'fi', 'sk', 'hr', 'lt', 'sl', 'lv', 'et', 'ga', 'mt']


def tsv(path):
    out = {}
    if not os.path.exists(path):
        return out
    for line in open(path, encoding='utf-8'):
        line = line.rstrip('\n')
        if '\t' not in line:
            continue
        a, b = line.split('\t', 1)
        if a.isdigit() and b:
            out[int(a)] = b
    return out


BO_K = json.load(open(os.path.join(D, 'keys.json'), encoding='utf-8'))
G_K = json.load(open(os.path.join(D, 'games', 'keys.json'), encoding='utf-8'))
BO_I = {k: i for i, k in enumerate(BO_K)}
G_I = {k: i for i, k in enumerate(G_K)}
TR = {l: (tsv(os.path.join(D, l + '.tsv')), tsv(os.path.join(D, 'games', l + '.tsv'))) for l in LANGS}


def look(l, k):
    bo, g = TR[l]
    if k in BO_I and BO_I[k] in bo:
        return bo[BO_I[k]]
    if k in G_I and G_I[k] in g:
        return g[G_I[k]]
    return None


for game in ('pyramide', 'vagon', 'poker'):
    keys = json.load(open(os.path.join(D, 'games', f'keys-{game}.json'), encoding='utf-8'))
    keys += [k for k in json.load(open(os.path.join(D, 'games', 'extra.json'), encoding='utf-8')) if k not in keys]  # mots glissés dans des phrases
    out_dir = os.path.join(ROOT, 'tools', 'games', game, 'i18n')
    os.makedirs(out_dir, exist_ok=True)
    stats = []
    for l in LANGS:
        K, T, own = [], [], 0
        for k in keys:
            t = look(l, k)
            if t is not None:
                own += 1
            else:
                t = look('en', k)
            if t is None or t == k:
                continue
            K.append(k)
            T.append(t)
        open(os.path.join(out_dir, l + '.js'), 'w', encoding='utf-8').write(
            '/* généré par tools/i18n/build_games.py */\nwindow.I18N_DATA=' + json.dumps({'k': K, 't': T}, ensure_ascii=False, separators=(',', ':')) + ';\n')
        stats.append(f'{l} {own}/{len(keys)}')
    print(game, ' · '.join(stats[:6]), '…')
