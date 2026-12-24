"""
Potencial de Lennard-Jones entre dois atomos de uma molecula diatomica:

    U(x) = D[(a/x)^12 - 2(a/x)^6]

onde x = r12 e a distancia interatomica, a e a posicao de equilibrio (U
minimo) e D e a energia de dissociacao. Em unidades reduzidas u=U/D e
xi=x/a, a expressao fica

    u(xi) = xi^(-12) - 2*xi^(-6)

com minimo em xi=1, onde u=-1 (ou seja, U(a)=-D).

Plota u(xi) vs xi, marcando o poco de potencial, o ponto de equilibrio
(xi=1, u=-1) e o regime repulsivo (xi<1) / atrativo (xi>1).
"""
import numpy as np
import matplotlib.pyplot as plt

xi = np.linspace(0.85, 2.5, 500)
u = xi**-12 - 2 * xi**-6

fig, ax = plt.subplots(figsize=(7, 4.5))
ax.plot(xi, u, color="#0A66C2", lw=2.2)
ax.axhline(0, color="gray", lw=0.8)
ax.axhline(-1, color="gray", lw=0.8, ls=":")
ax.axvline(1, color="gray", lw=0.8, ls=":")
ax.plot([1], [-1], "o", color="#C0392B", zorder=5)
ax.annotate("equilíbrio: x=a\nU=-D (mínimo)", xy=(1, -1), xytext=(1.3, -0.6),
            arrowprops=dict(arrowstyle="->", color="gray"))
ax.annotate("repulsivo\n(x<a)", xy=(0.92, 1.5), color="#C0392B")
ax.annotate("atrativo\n(x>a)", xy=(1.6, -0.3), color="#2E7D32")
ax.set_xlabel("x/a")
ax.set_ylabel("U/D")
ax.set_title("Potencial de Lennard-Jones: U/D = (x/a)⁻¹² − 2(x/a)⁻⁶")
ax.set_ylim(-1.5, 2.5)
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig("resultado.png", dpi=150)

print("Minimo de u(xi):")
xi_min = 1.0
print(f"  xi = {xi_min}, u = {xi_min**-12 - 2*xi_min**-6:.4f}  (U(a) = -D)")
print("Forca reduzida f(xi) = -du/dxi = 12*(xi^-13 - xi^-7):")
for v in (0.9, 1.0, 1.2, 1.5):
    f = 12 * (v**-13 - v**-7)
    print(f"  xi={v}: f={f:.4f}  ({'repulsiva' if f>0 else 'atrativa' if f<0 else 'nula (equilibrio)'})")
