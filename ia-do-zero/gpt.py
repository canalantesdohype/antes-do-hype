"""Um GPT pequeno do zero, em Python puro. Aprende com nomes.txt e inventa nomes.

python3 gpt.py [semente]      python3 gpt.py --teste  (confere as derivadas)

Ideia inspirada no microgpt, de Andrej Karpathy (https://karpathy.github.io/2026/02/12/microgpt/).
"""
import math
import random
import sys
import time

N, CABECAS, CONTEXTO, PASSOS, LOTE = 16, 4, 16, 2000, 4
LETRAS = ".abcdefghijklmnopqrstuvwxyz"  # o ponto marca começo e fim do nome

# --- 1. Contas que sabem voltar: cada operação guarda na fita como corrigir suas entradas
fita = []


class Vetor:
    def __init__(self, v):
        self.v, self.g = v, [0.0] * len(v)


def anota(v, volta):
    saida = Vetor(v)
    fita.append(lambda: volta(saida.g))
    return saida


def soma(a, b):
    def volta(g):
        for i, gi in enumerate(g):
            a.g[i] += gi
            b.g[i] += gi
    return anota([x + y for x, y in zip(a.v, b.v)], volta)


def multiplica(matriz, x):
    def volta(g):
        for linha, gi in zip(matriz, g):
            if gi:
                linha.g = [a + gi * b for a, b in zip(linha.g, x.v)]
                x.g = [a + gi * b for a, b in zip(x.g, linha.v)]
    return anota([sum(a * b for a, b in zip(linha.v, x.v)) for linha in matriz], volta)


def relu(x):
    def volta(g):
        x.g = [a + (gi if v > 0 else 0) for a, gi, v in zip(x.g, g, x.v)]
    return anota([max(0.0, v) for v in x.v], volta)


def normaliza(x):
    n = len(x.v)
    e = (sum(v * v for v in x.v) / n + 1e-5) ** -0.5

    def volta(g):
        p = sum(gi * v for gi, v in zip(g, x.v)) * e ** 3 / n
        x.g = [a + gi * e - p * v for a, gi, v in zip(x.g, g, x.v)]
    return anota([v * e for v in x.v], volta)


def softmax(v):
    m = max(v)
    e = [math.exp(x - m) for x in v]
    t = sum(e)
    return [x / t for x in e]


def atencao(q, chaves, valores):
    """Cada letra olha para as anteriores e decide de quais puxar informação."""
    d = N // CABECAS
    saida, pesos = [], []
    for i in range(0, N, d):
        p = softmax([sum(q.v[j] * k.v[j] for j in range(i, i + d)) / d ** 0.5 for k in chaves])
        pesos.append(p)
        saida += [sum(pt * val.v[j] for pt, val in zip(p, valores)) for j in range(i, i + d)]

    def volta(g):
        for i, p in zip(range(0, N, d), pesos):
            notas = [sum(g[j] * val.v[j] for j in range(i, i + d)) for val in valores]
            media = sum(pt * nt for pt, nt in zip(p, notas))
            for pt, nt, k, val in zip(p, notas, chaves, valores):
                s = pt * (nt - media) / d ** 0.5
                for j in range(i, i + d):
                    val.g[j] += pt * g[j]
                    q.g[j] += s * k.v[j]
                    k.g[j] += s * q.v[j]
    return anota(saida, volta)


def erro(x, certa, escala=1.0):
    """Quanto menor a chance dada à letra certa, maior o erro."""
    p = softmax(x.v)

    def volta(_):
        x.g = [a + escala * (pi - (i == certa)) for i, (a, pi) in enumerate(zip(x.g, p))]
    anota([0.0], volta)
    return -math.log(p[certa])


# --- 2. O modelo: números sorteados, que o treino vai ajustar
def sorteia(linhas, colunas):
    return [Vetor([random.gauss(0, 0.08) for _ in range(colunas)]) for _ in range(linhas)]


def cria():
    return {"letra": sorteia(27, N), "posicao": sorteia(CONTEXTO, N), "q": sorteia(N, N), "k": sorteia(N, N),
            "v": sorteia(N, N), "junta": sorteia(N, N), "abre": sorteia(4 * N, N), "fecha": sorteia(N, 4 * N),
            "saida": sorteia(27, N)}


def preve(m, letra, pos, chaves, valores):
    x = normaliza(soma(m["letra"][letra], m["posicao"][pos]))
    y = normaliza(x)
    chaves.append(multiplica(m["k"], y))
    valores.append(multiplica(m["v"], y))
    x = soma(x, multiplica(m["junta"], atencao(multiplica(m["q"], y), chaves, valores)))
    x = soma(x, multiplica(m["fecha"], relu(multiplica(m["abre"], normaliza(x)))))
    return multiplica(m["saida"], x)


def le(m, nome, escala=1.0):
    ids = [LETRAS.index(c) for c in f".{nome}."][:CONTEXTO + 1]
    chaves, valores = [], []
    erros = [erro(preve(m, a, i, chaves, valores), b, escala / (len(ids) - 1)) for i, (a, b) in enumerate(zip(ids, ids[1:]))]
    return sum(erros) / len(erros)


def inventa(m, sorte, temperatura=0.7):
    letra, nome, chaves, valores = 0, "", [], []
    for pos in range(CONTEXTO):
        p = softmax([v / temperatura for v in preve(m, letra, pos, chaves, valores).v])
        letra = sorte.choices(range(27), p)[0]
        if letra == 0:
            break
        nome += LETRAS[letra]
    fita.clear()
    return nome


def proxima(m, comeco):
    chaves, valores = [], []
    for pos, c in enumerate("." + comeco):
        x = preve(m, LETRAS.index(c), pos, chaves, valores)
    fita.clear()
    chances = sorted(zip(softmax(x.v), LETRAS), reverse=True)[:5]
    return f"depois de '{comeco}': " + ", ".join(f"{'fim' if c == '.' else c} {p:.0%}" for p, c in chances)


def mede(m, nomes):
    total = sum(le(m, n) for n in nomes) / len(nomes)
    fita.clear()
    return total


# --- 3. O treino: errar, voltar pela fita, ajustar um pouco, repetir
def treina(m, nomes, ao_passar=lambda passo: None):
    linhas = [l for matriz in m.values() for l in matriz]
    m1 = [[0.0] * len(l.v) for l in linhas]
    m2 = [[0.0] * len(l.v) for l in linhas]
    for passo in range(PASSOS):
        ao_passar(passo)
        for nome in random.sample(nomes, LOTE):
            le(m, nome, 1 / LOTE)
        for volta in reversed(fita):
            volta()
        fita.clear()
        taxa = 0.01 * (1 - passo / PASSOS)
        c1, c2 = 1 - 0.9 ** (passo + 1), 1 - 0.99 ** (passo + 1)
        for i, l in enumerate(linhas):  # Adam
            m1[i] = [0.9 * a + 0.1 * g for a, g in zip(m1[i], l.g)]
            m2[i] = [0.99 * a + 0.01 * g * g for a, g in zip(m2[i], l.g)]
            l.v = [v - taxa * (a / c1) / ((b / c2) ** 0.5 + 1e-8) for v, a, b in zip(l.v, m1[i], m2[i])]
            l.g = [0.0] * len(l.v)
    ao_passar(PASSOS)


def teste():
    random.seed(1)
    m = cria()
    le(m, "maria")
    for volta in reversed(fita):
        volta()
    fita.clear()
    for nome, matriz in m.items():
        for l in matriz[:3] + [matriz[13]]:  # 13 = letra "m"
            for j in (0, 7, N - 1):
                v, h = l.v[j], 1e-5
                l.v[j] = v + h
                a = le(m, "maria")
                l.v[j] = v - h
                b = le(m, "maria")
                l.v[j] = v
                fita.clear()
                assert abs((a - b) / (2 * h) - l.g[j]) < 1e-6, (nome, j, (a - b) / (2 * h), l.g[j])
    print("derivadas conferidas")


if __name__ == "__main__":
    if "--teste" in sys.argv:
        sys.exit(teste())
    random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    nomes = open("nomes.txt").read().split()
    random.shuffle(nomes)
    corte = min(500, len(nomes) // 5)
    prova, estudo = nomes[:corte], nomes[corte:]  # a prova nunca entra no treino
    m = cria()
    print(len(estudo), "nomes de treino,", len(prova), "de prova,", sum(len(l.v) for x in m.values() for l in x), "números ajustáveis")
    inicio, pausa = time.time(), 0.0

    def mostra(passo):
        global pausa
        if passo in (0, 100, 500, 1000, PASSOS):
            t = time.time()
            print(f"passo {passo:4d} | {t - inicio - pausa:5.1f} s | erro na prova {mede(m, prova):.2f} |",
                  " ".join(inventa(m, random.Random(i)) or "-" for i in range(6)), flush=True)
            pausa += time.time() - t

    comecos = ("mari", "fr", "jo", "edils")
    print("antes do treino,", proxima(m, "mari"))
    treina(m, estudo, mostra)
    print("\n".join(proxima(m, c) for c in comecos))
    sorte = random.Random(0)
    feitos = [inventa(m, sorte) for _ in range(200)]
    print("primeiros 20:", " ".join(f"{n}{'*' if n in nomes else ''}" for n in feitos[:20]))
    print("de 200:", sum(n in estudo for n in feitos), "estavam no treino,", sum(n in prova for n in feitos), "na prova,",
          sum(n not in nomes for n in feitos), "em nenhum dos dois")
    print("inventados:", " ".join(dict.fromkeys(n for n in feitos if n and n not in nomes)))
