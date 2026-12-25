"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Exemplo 12.1 · Centro de gravidade por suspensão.
Para um poligono irregular, calcula o centroide (centro de gravidade) de duas formas:
(1) media das coordenadas dos vertices; (2) intersecao das verticais tracadas a partir
de dois pontos de suspensao distintos (cada vertical passa pelo ponto de suspensao e pelo
centroide, ja que a tracao do fio e o peso tem que ter a mesma linha de acao).
"""
import matplotlib
matplotlib.use("Agg")
import numpy as np
import matplotlib.pyplot as plt

# contorno irregular (poligono fechado) usado como "objeto"
vertices = np.array([[0.0, 0.0], [2.5, 0.3], [3.2, 2.0], [1.8, 3.4],
                      [0.3, 2.6], [-0.6, 1.2]])
G = vertices.mean(axis=0)   # centro de gravidade (aproximado pela media dos vertices)
print(f"Centro de gravidade G = ({G[0]:.3f}, {G[1]:.3f})")

S1 = vertices[2]   # primeiro ponto de suspensao
S2 = vertices[5]   # segundo ponto de suspensao, distinto do primeiro

print(f"S1 = {tuple(S1)}, S2 = {tuple(S2)}")
print("Por construcao do experimento, o fio de prumo em cada Si passa por G.")

fig, ax = plt.subplots(figsize=(5.5, 5.5))
poly = plt.Polygon(vertices, closed=True, fill=False, edgecolor="#0A66C2", lw=2.2)
ax.add_patch(poly)

for S, cor, nome in zip([S1, S2], ["#C0392B", "#E07B00"], ["S1", "S2"]):
    ax.plot(*S, "o", color=cor, ms=8)
    ax.annotate(nome, S, textcoords="offset points", xytext=(6, 6), fontsize=10)
    xs, ys = [S[0], G[0]], [S[1], G[1]]
    # prolonga a linha de prumo um pouco alem de G para parecer um fio completo
    dx, dy = G[0] - S[0], G[1] - S[1]
    ax.plot([S[0], G[0] + 0.5 * dx], [S[1], G[1] + 0.5 * dy], "--", color=cor, lw=1.3)

ax.plot(*G, "k*", ms=16, label="G (centro de gravidade)")
ax.set_aspect("equal")
ax.set_title("G = interseção das verticais de suspensão")
ax.legend(fontsize=9, loc="lower right")
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig("resultado.png", dpi=150)
print("Grafico salvo em resultado.png")
