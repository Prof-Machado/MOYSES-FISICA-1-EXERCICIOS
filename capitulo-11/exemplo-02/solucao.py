"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Exemplo 11.2 · Torque de um binário.
Confere numericamente que, com F_ext=0 (binario F,-F), o torque independe do ponto
de referencia escolhido, e desenha o diagrama do haltere + binario.
"""
import matplotlib
matplotlib.use("Agg")
import numpy as np
import matplotlib.pyplot as plt

# binario: forcas aplicadas em p1 e p2, iguais e opostas
F = np.array([0.0, 8.0])        # N, forca em p1
p1 = np.array([-1.5, 0.6])      # m
p2 = np.array([1.5, -0.6])      # m
forcas = [F, -F]
pontos = [p1, p2]

def torque(ref):
    """Soma dos torques (componente z) em relacao ao ponto `ref`."""
    tau = 0.0
    for p, f in zip(pontos, forcas):
        r = p - ref
        tau += r[0] * f[1] - r[1] * f[0]   # produto vetorial 2D -> escalar
    return tau

referencias = [np.array([0.0, 0.0]), np.array([2.0, 1.0]), np.array([-3.0, -2.0])]
taus = [torque(ref) for ref in referencias]
for ref, tau in zip(referencias, taus):
    print(f"Torque em relacao a {tuple(ref)}: tau = {tau:.3f} N*m")
assert np.allclose(taus, taus[0]), "O torque do binario deveria ser o mesmo em qualquer referencia"

# braco de alavanca: distancia entre as duas retas de acao (paralelas a F)
F_hat = F / np.linalg.norm(F)
normal = np.array([-F_hat[1], F_hat[0]])
b = abs(np.dot(p1 - p2, normal))
tau_Fb = np.linalg.norm(F) * b
print(f"Braco de alavanca b = {b:.3f} m  ->  F*b = {tau_Fb:.3f} N*m")
assert np.isclose(abs(taus[0]), tau_Fb)

fig, ax = plt.subplots(figsize=(5.5, 5))
ax.plot(*zip(p1, p2), "o-", color="#0A66C2", lw=2.5, ms=9, label="haltere (barra)")
for p, f, cor in zip(pontos, forcas, ["#C0392B", "#E07B00"]):
    ax.annotate("", xy=p + f * 0.12, xytext=p,
                arrowprops=dict(arrowstyle="->", color=cor, lw=2.2))
for ref, cor in zip(referencias, ["#333333", "#7F8C8D", "#95A5A6"]):
    ax.plot(*ref, "x", color=cor, ms=8, mew=2)
ax.plot([], [], "x", color="#555555", label="pontos de referência testados")
ax.set_aspect("equal")
ax.set_title("Binário F,−F: mesmo torque em qualquer referência")
ax.legend(fontsize=8, loc="lower right")
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig("resultado.png", dpi=150)
print("Grafico salvo em resultado.png")
