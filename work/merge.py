"""Assemble Translate.txt from skeleton + keys_XX + tr_XX, with checks."""
import re, os, glob, sys
here = os.path.dirname(os.path.abspath(__file__))
out_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, 'Translate.txt')
unesc_eq = re.compile(r'(?<!\\)=')

trans = {}
problems = []
for kf in sorted(glob.glob(os.path.join(here, 'keys_*.txt'))):
    idx = kf[-6:-4]
    keys = open(kf, encoding='utf-8').read().split('\n')[:-1]
    tf = os.path.join(here, f'tr_{idx}.txt')
    if not os.path.exists(tf):
        problems.append(f'paquet {idx}: pas encore traduit')
        continue
    got = {}
    for ln in open(tf, encoding='utf-8').read().split('\n'):
        if not ln.strip():
            continue
        n, _, t = ln.partition('|')
        got[int(n)] = t
    for i, k in enumerate(keys, 1):
        if i not in got:
            problems.append(f'paquet {idx} ligne {i} manquante: {k[:60]}')
            continue
        t = got[i]
        if t == '-':
            continue
        if t == '=':
            t = k
            if k.startswith(('r:', 'sr:')):
                problems.append(f'paquet {idx} ligne {i}: regex sans traduction')
        t = unesc_eq.sub(r'\\=', t)
        # checks
        if k.startswith(('r:', 'sr:')):
            ngroups = len(re.findall(r'(?<!\\)\((?!\?)', k))
            for g in re.findall(r'\$(\d+)', t):
                if int(g) > ngroups:
                    problems.append(f'paquet {idx} ligne {i}: ${g} > {ngroups} groupes')
        else:
            for pat in (r'\{\d+\}', r'\\n', r'</?[a-zA-Z]+'):
                a = sorted(re.findall(pat, k)); b = sorted(re.findall(pat, t))
                if pat == r'\\n':
                    if len(a) != len(b):
                        problems.append(f'paquet {idx} ligne {i}: \\n {len(a)}->{len(b)}')
                elif a != b and not (idx == '00' and i == 1):
                    problems.append(f'paquet {idx} ligne {i}: balises {a} -> {b}')
        trans[k] = t

out = ['// =====================================================',
       '//  Schedule I - Traduction française',
       '//  Traduction FR by Patouuu',
       '// =====================================================', '']
for ln in open(os.path.join(here, 'skeleton.txt'), encoding='utf-8').read().split('\n'):
    if not ln:
        continue
    kind, _, t = ln.partition('\t')
    if kind == 'blank':
        out.append('')
    elif kind == 'comment':
        t = re.sub(r'\s*By \w+\s*$', '', t, flags=re.I)
        out.append(t)
    elif t in trans:
        out.append(f'{t}={trans.pop(t)}')
if trans:
    out += ['', '##Ajouts by Patouuu (textes du jeu 0.4.7 absents avant)##', '']
    out += [f'{k}={v}' for k, v in trans.items()]
open(out_path, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(problems) if problems else 'Aucun problème.')
print('->', out_path)
