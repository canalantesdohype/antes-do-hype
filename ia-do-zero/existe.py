"""Dos nomes que o modelo inventou, quantos brasileiros têm? Censo 2010, IBGE. Não aparecer não prova que ninguém tem (o menor valor visto foi 20).

python3 existe.py resultado_1.txt
"""
import json
import sys
import urllib.request

nomes = [l for l in open(sys.argv[1]) if l.startswith("inventados:")][0].split()[1:]
achados = {}
for i in range(0, len(nomes), 20):
    url = "https://servicodados.ibge.gov.br/api/v2/censos/nomes/" + "%7C".join(nomes[i:i + 20])
    with urllib.request.urlopen(url, timeout=30) as r:
        for x in json.load(r):
            achados[x["nome"].lower()] = sum(p["frequencia"] for p in x["res"])
print(len(nomes), "nomes diferentes fora da lista;", len(achados), "existem no Censo 2010")
print("existem:", ", ".join(f"{n} {q}" for n, q in sorted(achados.items(), key=lambda x: -x[1])))
print("não aparecem:", " ".join(n for n in nomes if n not in achados))
