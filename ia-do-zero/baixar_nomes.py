"""Os 5.000 nomes mais comuns do Censo 2022 (IBGE) -> nomes.txt, um por linha, do mais comum ao menos comum."""
import json
import urllib.request
from concurrent.futures import ThreadPoolExecutor

URL = "https://servicodados.ibge.gov.br/api/v3/nomes/2022/localidade/0/ranking/nome?page={}"


def pagina(n):
    with urllib.request.urlopen(URL.format(n), timeout=30) as r:
        return [(i["rank"], i["nome"], i["frequencia"]) for i in json.load(r)["items"]]


with ThreadPoolExecutor(6) as ex:
    itens = sorted(i for p in ex.map(pagina, range(1, 168)) for i in p)[:5000]
nomes = [n for _, n, _ in itens]
assert len(set(nomes)) == 5000 and all(n.isascii() and n.isalpha() and n.islower() for n in nomes)
open("nomes.txt", "w").write("\n".join(nomes) + "\n")
print(len(nomes), "nomes, de", itens[0], "a", itens[-1], "| mais longo:", max(nomes, key=len))
