#!/usr/bin/env python3
"""Injecte les traductions dans index.html.

Le jeu est écrit en français. Les textes affichés sont traduits à l'écran
(voir le module « Langues » en haut du script de index.html).

  keys.json : liste des textes français, dans un ordre fixe
              (les nouveaux textes sont ajoutés à la fin par extract.js :
               npm i acorn acorn-walk ; node tools/i18n/extract.js tools/i18n/keys.json index.html app/index.html)
  xx.tsv    : traductions, une par ligne : « numéro<TAB>texte »
              {0}, {1}… reprennent les morceaux variables du texte français.
              Pluriel : {0|one:gorgée|other:gorgées} choisit la forme selon le nombre {0}.

usage : python3 tools/i18n/build.py [index.html]
"""
import json, os, re, sys
D = os.path.dirname(os.path.abspath(__file__))
page = sys.argv[1] if len(sys.argv) > 1 else os.path.join(D, '..', '..', 'index.html')
keys = json.load(open(os.path.join(D, 'keys.json'), encoding='utf8'))
ORDER = ['en','de','es','it','pt','nl','pl','ro','el','cs','hu','sv','bg','da','fi','sk','hr','lt','sl','lv','et','ga','mt']
PH = re.compile(r'\{(\d+)(?:\|[^{}]*)?\}')
blocks = ['<script type="application/json" id="i18n-keys">' + json.dumps(keys, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + '</script>']
report = []
for lang in ORDER:
    f = os.path.join(D, lang + '.tsv')
    if not os.path.exists(f):
        continue
    arr = [None] * len(keys)
    bad = 0
    for ln, line in enumerate(open(f, encoding='utf8'), 1):
        line = line.rstrip('\n')
        if not line.strip() or line.startswith('#'):
            continue
        i, _, t = line.partition('\t')
        try:
            i = int(i)
        except ValueError:
            print(f'{lang}.tsv:{ln} ligne ignorée'); bad += 1; continue
        if not (0 <= i < len(keys)) or not t:
            print(f'{lang}.tsv:{ln} numéro {i} invalide'); bad += 1; continue
        t = t.replace('\\n', '\n')
        kp = set(PH.findall(keys[i])); tp = set(PH.findall(t))
        if tp - kp:
            print(f'{lang}.tsv:{ln} [{i}] variable inconnue {tp-kp} : {t}'); bad += 1; continue
        arr[i] = t
    n = sum(x is not None for x in arr)
    report.append(f'{lang} {n}/{len(keys)}' + (f' ({bad} erreurs)' if bad else ''))
    blocks.append(f'<script type="application/json" id="i18n-{lang}">' + json.dumps(arr, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + '</script>')
html = open(page, encoding='utf8').read()
a, b = html.index('<!--I18N-->'), html.index('<!--/I18N-->')
html = html[:a] + '<!--I18N-->\n' + '\n'.join(blocks) + '\n' + html[b:]
open(page, 'w', encoding='utf8').write(html)
print('langues :', ', '.join(report) or 'aucune')
