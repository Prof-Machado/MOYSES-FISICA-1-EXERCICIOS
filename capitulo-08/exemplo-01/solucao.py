"""
CM de uma placa triangular homogenea.

O CM de uma distribuicao homogenea com eixo de simetria esta sobre esse
eixo. Cada mediana de um triangulo (segmento que liga um vertice ao ponto
medio do lado oposto) e um eixo de simetria da distribuicao de massa,
porque ela divide o triangulo em faixas finas paralelas ao lado oposto,
e a mediana corta cada faixa ao meio. Logo o CM tem que estar sobre as
tres medianas simultaneamente, ou seja, no seu unico ponto comum (o
baricentro/centroide), situado a 2/3 do caminho de cada vertice ate o
ponto medio do lado oposto.

Para um triangulo de vertices A, B, C (massa uniforme), isso equivale a

    CM = (A + B + C) / 3

Este script usa um triangulo concreto, calcula as 3 medianas e o CM pela
formula acima, confirma que o CM cai a 2/3 de cada mediana (a partir do
vertice) e reproduz a Fig. 8.9 do livro.
"""
import numpy as np
import matplotlib.pyplot as plt

A = np.array([0.0, 0.0])
B = np.array([6.0, 0.0])
C = np.array([3.0, 5.0])

M1 = (A + B) / 2  # ponto medio do lado AB (oposto a C)
M2 = (A + C) / 2  # ponto medio do lado AC (oposto a B)
M3 = (B + C) / 2  # ponto medio do lado BC (oposto a A)

CM = (A + B + C) / 3

# confirma que o CM esta a 2/3 de cada mediana, partindo do vertice
for nome, V, M in [("CM1 (C->M1)", C, M1), ("BM2 (B->M2)", B, M2), ("AM3 (A->M3)", A, M3)]:
    ponto_23 = V + (2 / 3) * (M - V)
    print(f"{nome}: ponto a 2/3 = {ponto_23}, CM = {CM}, diferenca = {np.linalg.norm(ponto_23 - CM):.2e}")

fig, ax = plt.subplots(figsize=(6, 5.5))
triangulo = plt.Polygon([A, B, C], fill=False, edgecolor="#0A66C2", lw=2)
ax.add_patch(triangulo)

# as tres medianas
for V, M in [(C, M1), (B, M2), (A, M3)]:
    ax.plot([V[0], M[0]], [V[1], M[1]], "--", color="gray", lw=1.2)

for P, nome in [(A, "A"), (B, "B"), (C, "C")]:
    ax.plot(*P, "o", color="#0A66C2")
    ax.annotate(nome, P, textcoords="offset points", xytext=(-12, 4), fontsize=11)

for P, nome in [(M1, "M1"), (M2, "M2"), (M3, "M3")]:
    ax.plot(*P, "s", color="gray", ms=4)
    ax.annotate(nome, P, textcoords="offset points", xytext=(6, -3), fontsize=9, color="gray")

ax.plot(*CM, "*", color="#C0392B", ms=16, zorder=5)
ax.annotate("CM", CM, textcoords="offset points", xytext=(8, 6), fontsize=11, color="#C0392B")

ax.set_aspect("equal")
ax.set_title("CM de placa triangular: intersecção das 3 medianas")
ax.axis("off")
fig.tight_layout()
fig.savefig("resultado.png", dpi=150)

print(f"\nCM = (A+B+C)/3 = {CM}")
