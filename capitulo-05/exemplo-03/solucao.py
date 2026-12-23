"""
Sistema de duas polias e dois fios (uma polia fixa, outra movel presa a m2):
isolando a massa m1 e o conjunto (m2 + polia movel), com o vinculo de fio
inextensivel (l1 + 2*l2 = constante, logo a2 = -a1/2), a 2a lei de Newton da

    a = 2*(m2 - 2*m1)*g / (4*m1 + m2)      (aceleracao de m1, positiva p/ cima)
    T = 3*m1*m2*g / (4*m1 + m2)            (tensao do fio)

com equilibrio (a=0) em m1 = m2/2. Plota a/g em funcao da razao x = m2/m1,
mostrando a troca de sinal exatamente em x = 2.
"""
import numpy as np
import matplotlib.pyplot as plt

g = 9.8  # m/s^2

x = np.linspace(0.05, 6, 400)  # x = m2/m1
a_over_g = 2 * (x - 2) / (4 + x)

fig, ax = plt.subplots(figsize=(6.5, 4.5))
ax.plot(x, a_over_g, color="#0A66C2", lw=2.2)
ax.axhline(0, color="gray", lw=0.8)
ax.axvline(2, color="#C0392B", ls="--", lw=1.2, label="x = m₂/m₁ = 2 (equilíbrio)")
ax.plot([2], [0], "o", color="#C0392B", zorder=5)
ax.fill_between(x, a_over_g, 0, where=(x > 2), color="#0A66C2", alpha=0.08)
ax.set_xlabel("x = m₂/m₁")
ax.set_ylabel("a/g — aceleração de m₁ (positiva para cima)")
ax.set_title("Sistema de duas polias: a/g = 2(x−2)/(4+x)")
ax.set_xlim(0, 6)
ax.grid(alpha=0.3)
ax.legend(loc="lower right")
fig.tight_layout()
fig.savefig("resultado.png", dpi=150)

print("a/g = 2*(m2/m1 - 2)/(4 + m2/m1)")
for xv in (0.5, 1, 2, 3, 4):
    av = 2 * (xv - 2) / (4 + xv)
    print(f"  m2/m1={xv:4.1f} -> a/g = {av:+.4f}")
print("\nEquilibrio em m2/m1 = 2, ou seja, m1 = m2/2")
