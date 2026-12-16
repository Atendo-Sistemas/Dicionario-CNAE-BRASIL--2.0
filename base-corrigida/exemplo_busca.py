#!/usr/bin/env python3
"""Busca por segmento/termo sobre a base corrigida (demonstração da lógica
que vai para o sistema de pesquisa)."""
import csv, os, re, unicodedata, difflib, sys

OUT = os.path.dirname(os.path.abspath(__file__))

def norm(s):
    s = unicodedata.normalize('NFKD', s or '')
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]', ' ', s.lower())).strip()

cnaes = {r['codigo_cnae']: r for r in csv.DictReader(open(os.path.join(OUT, 'cnaes.csv'), encoding='utf-8'))}
termos = list(csv.DictReader(open(os.path.join(OUT, 'termos.csv'), encoding='utf-8')))
for t in termos:
    t['relevancia'] = int(t['relevancia'])

def buscar(q, limite=8):
    qn = norm(q)
    qtokens = set(qn.split())
    melhor = {}
    for t in termos:
        tn = t['termo_normalizado']
        if tn == qn:
            score = 1000 + t['relevancia']
        elif tn.startswith(qn + ' ') or tn.startswith(qn):
            score = 700 + t['relevancia']
        elif qtokens and qtokens <= set(tn.split()):
            score = 500 + t['relevancia'] - len(tn)
        elif qn in tn:
            score = 300 + t['relevancia']
        else:
            continue
        cod = t['codigo_cnae']
        if cod not in melhor or score > melhor[cod][0]:
            melhor[cod] = (score, t)
    if not melhor:  # sugestão por semelhança (erro de digitação)
        candidatos = difflib.get_close_matches(qn, [t['termo_normalizado'] for t in termos], n=20, cutoff=0.75)
        for t in termos:
            if t['termo_normalizado'] in candidatos:
                cod = t['codigo_cnae']
                score = 200 + t['relevancia']
                if cod not in melhor or score > melhor[cod][0]:
                    melhor[cod] = (score, t)
    ordenado = sorted(melhor.items(), key=lambda kv: -kv[1][0])[:limite]
    return [(cod, cnaes[cod]['descricao'], t['termo'], t['tipo']) for cod, (_, t) in ordenado]

if __name__ == '__main__':
    consultas = sys.argv[1:] or ['padaria', 'restaurante', 'advocacia', 'supermercado',
        'salão de beleza', 'oficina mecânica', 'clínica médica', 'escola', 'construção civil',
        'desenvolvimento de software', 'farmácia', 'academia', 'pet shop', 'imobiliária',
        'contabilidade', 'padaira', 'loja de roupas', 'transportadora', 'energia solar']
    for q in consultas:
        print(f"\n== {q}")
        for cod, desc, termo, tipo in buscar(q, 5):
            print(f"  {cod}  {desc}   [termo: {termo} | {tipo}]")
