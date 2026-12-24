"""
CM de uma placa trapezoidal homogenea, por decomposicao em dois triangulos.

Trapezio ABCD, com bases paralelas AB (base maior, embaixo) e DC (base
menor, em cima). M1 e o ponto medio de AB, M2 e o ponto medio de DC: o
segmento M1M2 e um eixo de simetria da distribuicao (cada faixa horizontal
e cortada ao meio por ele), logo o CM do trapezio esta sobre M1M2.

Por outro lado, a diagonal BD divide o trapezio em dois triangulos, ABD e
BCD, cada um ja resolvido no exemplo 1: o CM de cada triangulo e a media
dos seus 3 vertices. Tratando o trapezio como duas particulas (uma em
C1 = CM(ABD) com massa proporcional a area(ABD), outra em C2 = CM(BCD)
com massa proporcional a area(BCD)), o CM do conjunto fica sobre o
segmento C1C2, numa media ponderada pelas areas:

    CM = [area(ABD)*C1 + area(BCD)*C2] / [area(ABD) + area(BCD)]

Esse ponto tem que coincidir com a intersecção de C1C2 com M1M2 -- o
script calcula os dois CMs (pela definicao de simetria/M1M2 nao e usado
diretamente no calculo, apenas no grafico) e verifica que o CM obtido
pela decomposicao cai sobre a reta M1M2, confirmando a propriedade do
livro.
"""
import numpy as np
import matplotlib.pyplot as plt


def area(P, Q, R):
    return 0.5 * abs((Q[0] - P[0]) * (R[1] - P[1]) - (R[0] - P[0]) * (Q[1] - P[1]))


# trapezio ABCD: A, B na base maior (y=0); D, C na base menor (y=h)
A = np.array([0.0, 0.0])
B = np.array([6.0, 0.0])
C = np.array([4.0, 4.0])
D = np.array([1.0, 4.0])

M1 = (A + B) / 2  # ponto medio da base AB
M2 = (D + C) / 2  # ponto medio da base DC

C1 = (A + B + D) / 3  # CM do triangulo ABD
C2 = (B + C + D) / 3  # CM do triangulo BCD

a1 = area(A, B, D)
a2 = area(B, C, D)
CM = (a1 * C1 + a2 * C2) / (a1 + a2)

# confirma que CM esta sobre a reta M1M2 (colinear: area do "triangulo" = 0)
area_colinear = area(M1, M2, CM)
print(f"Area(ABD) = {a1}, Area(BCD) = {a2}")
print(f"C1 (CM triangulo ABD) = {C1}")
print(f"C2 (CM triangulo BCD) = {C2}")
print(f"CM do trapezio = {CM}")
print(f"Area(M1, M2, CM) = {area_colinear:.2e}  (~0 confirma que CM está sobre M1M2)")

fig, ax = plt.subplots(figsize=(6.5, 5.5))
trapezio = plt.Polygon([A, B, C, D], fill=False, edgecolor="#0A66C2", lw=2)
ax.add_patch(trapezio)
ax.plot([B[0], D[0]], [B[1], D[1]], "--", color="gray", lw=1)  # diagonal BD
ax.plot([M1[0], M2[0]], [M1[1], M2[1]], ":", color="#2E7D32", lw=1.5)  # eixo de simetria

for P, nome in [(A, "A"), (B, "B"), (C, "C"), (D, "D")]:
    ax.plot(*P, "o", color="#0A66C2")
    ax.annotate(nome, P, textcoords="offset points", xytext=(-12, 4), fontsize=11)

for P, nome in [(M1, "M1"), (M2, "M2")]:
    ax.plot(*P, "s", color="#2E7D32", ms=5)
    ax.annotate(nome, P, textcoords="offset points", xytext=(6, -4), fontsize=9, color="#2E7D32")

for P, nome in [(C1, "C1"), (C2, "C2")]:
    ax.plot(*P, "^", color="gray", ms=6)
    ax.annotate(nome, P, textcoords="offset points", xytext=(6, 4), fontsize=9, color="gray")

ax.plot([C1[0], C2[0]], [C1[1], C2[1]], "--", color="gray", lw=1)

ax.plot(*CM, "*", color="#C0392B", ms=16, zorder=5)
ax.annotate("CM", CM, textcoords="offset points", xytext=(8, -10), fontsize=11, color="#C0392B")

ax.set_aspect("equal")
ax.set_title("CM de placa trapezoidal: C1C2 ∩ M1M2")
ax.axis("off")
fig.tight_layout()
fig.savefig("resultado.png", dpi=150)
