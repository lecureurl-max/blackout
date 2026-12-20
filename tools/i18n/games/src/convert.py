"""Range les traductions écrites dans src/<langue>.txt au bon numéro de tools/i18n/games/keys.json.
Chaque ligne de src/<langue>.txt : « numéro<TAB>traduction » (numéro de la liste src/fr-v1.txt)
ou « texte français<TAB>traduction ». Usage : python3 convert.py [langue ...]"""
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
G = os.path.dirname(D)
V1 = {}
for line in open(os.path.join(D, 'fr-v1.txt'), encoding='utf-8'):
    a, b = line.rstrip('\n').split('\t', 1)
    V1[int(a)] = b
K = json.load(open(os.path.join(G, 'keys.json'), encoding='utf-8'))
IDX = {k: i for i, k in enumerate(K)}
langs = sys.argv[1:] or sorted(f[:-4] for f in os.listdir(D) if f.endswith('.txt') and f != 'fr-v1.txt')
for l in langs:
    out, miss = {}, []
    for line in open(os.path.join(D, l + '.txt'), encoding='utf-8'):
        line = line.rstrip('\n')
        if '\t' not in line:
            continue
        a, b = line.split('\t', 1)
        fr = V1.get(int(a)) if a.isdigit() else a
        if fr in IDX:
            out[IDX[fr]] = b
        else:
            miss.append(a)
    with open(os.path.join(G, l + '.tsv'), 'w', encoding='utf-8') as f:
        for i in sorted(out):
            f.write(f'{i}\t{out[i]}\n')
    print(l, len(out), 'traductions', ('· introuvables : ' + ', '.join(miss[:8])) if miss else '')
