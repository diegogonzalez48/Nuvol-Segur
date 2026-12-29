#!/usr/bin/env python3
"""Una persona pot fer això? Avalua polítiques com IAM: nega explícit > permet > nega per defecte.

Ús: pot.py politica.json [altra.json ...] s3:GetObject arn:aws:s3:::empresa-lab-web/index.html
No entén condicions (Condition), NotAction ni NotResource: si en troba, ho diu i s'atura.
"""
import json, re, sys


def encaixa(patro, valor):
    return re.fullmatch('.*'.join('.'.join(map(re.escape, t.split('?'))) for t in patro.split('*')), valor) is not None


def llista(x):
    return x if isinstance(x, list) else [x]


def pot(politiques, accio, recurs):
    permes = None
    for nom, p in politiques:
        for i, s in enumerate(llista(p['Statement']), 1):
            if extra := {'Condition', 'NotAction', 'NotResource'} & s.keys():
                raise ValueError(f"{nom}, regla {i}: no sé avaluar {', '.join(extra)}")
            if any(encaixa(a.lower(), accio.lower()) for a in llista(s['Action'])) and any(encaixa(r, recurs) for r in llista(s['Resource'])):
                if s['Effect'] == 'Deny':
                    return False, f'{nom}, regla {i}: ho nega explícitament'
                permes = permes or f'{nom}, regla {i}: ho permet'
    return (True, permes) if permes else (False, 'cap regla ho permet')


if __name__ == '__main__':
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    try:
        si, per_que = pot([(f, json.load(open(f, encoding='utf-8'))) for f in sys.argv[1:-2]], *sys.argv[-2:])
    except (OSError, ValueError, KeyError) as e:
        sys.exit(f'Error: {e}')
    print(f"{'SÍ' if si else 'NO'}  ({per_que})")
    sys.exit(not si)
