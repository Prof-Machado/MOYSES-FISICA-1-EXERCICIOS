"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Exemplo 13.1 · Força inercial num elevador/foguete.
Peso aparente m*|g-A| em funcao da aceleracao vertical A do elevador (positiva para cima).
"""
import matplotlib
matplotlib.use("Agg")
import numpy as np
import matplotlib.pyplot as plt

m = 70.0     # kg, massa do passageiro
g = 9.8      # m/s^2

A = np.linspace(-2 * g, 2 * g, 400)
peso_aparente = m * np.abs(g - A)
peso_normal = m * g

# conferencia: em A=0 (elevador parado ou em MRU) o peso aparente e o peso normal
assert np.isclose(m * abs(g - 0.0), peso_normal)
# em A=g (queda livre) o peso aparente e zero
assert np.isclose(m * abs(g - g), 0.0)
print(f"Peso normal (A=0): {peso_normal:.1f} N")
print(f"Peso aparente em A=g (queda livre): {m*abs(g-g):.1f} N")
print(f"Peso aparente subindo com A=+3 m/s^2: {m*abs(g-3):.1f} N")

fig, ax = plt.subplots(figsize=(5.5, 4.5))
ax.plot(A, peso_aparente, color="#0A66C2", lw=2.2, label=r"peso aparente $m|g-A|$")
ax.axhline(peso_normal, color="#999999", ls="--", lw=1.2, label=r"peso normal $mg$")
ax.axvline(g, color="#C0392B", ls=":", lw=1.5, label=r"$A=g$ (queda livre: $a\prime=0$)")
ax.plot(g, 0, "ko", ms=6, zorder=5)
ax.set_xlabel(r"$A$ (m/s$^2$, positiva para cima)")
ax.set_ylabel("Peso aparente (N)")
ax.set_title("Peso aparente no elevador acelerado")
ax.legend(fontsize=8, loc="upper left")
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig("resultado.png", dpi=150)
print("Grafico salvo em resultado.png")
