"""O mesmo modelo treinado, sorteando com três temperaturas.  python3 temperatura.py"""
import random

import gpt

random.seed(1)
nomes = open("nomes.txt").read().split()
random.shuffle(nomes)
m = gpt.cria()
gpt.treina(m, nomes[500:])
for t in (0.1, 0.7, 1.5):
    sorte = random.Random(0)
    print(t, " ".join(gpt.inventa(m, sorte, t) or "-" for _ in range(12)))
