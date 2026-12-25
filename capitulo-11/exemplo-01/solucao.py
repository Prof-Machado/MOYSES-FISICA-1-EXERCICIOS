"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Exemplo 11.1 · Disco puxado por um fio.
Momento angular l = I*omega = m*r^2*omega conservado enquanto o fio reduz o raio r.
"""
import matplotlib
matplotlib.use("Agg")
import numpy as np
import matplotlib.pyplot as plt

m = 0.20       # kg, massa da pecinha
l = 0.05       # kg*m^2/s, momento angular conservado (fixado por uma condicao inicial)

r = np.linspace(0.02, 0.20, 400)      # raio variando de 2 cm a 20 cm
omega = l / (m * r**2)                # l = m r^2 omega  =>  omega = l/(m r^2)
I = m * r**2
v = omega * r

# conferência numérica: I*omega deve ser constante
Iw = I * omega
assert np.allclose(Iw, l), "I*omega deveria ser constante e igual a l"
print(f"Momento angular l = {l} kg m^2/s (conservado: desvio max = {np.ptp(Iw):.2e})")
print(f"Em r=0.10 m: I={m*0.10**2:.4f} kg m^2, omega={l/(m*0.10**2):.2f} rad/s, v={l/(m*0.10):.3f} m/s")

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(5.5, 6), sharex=True)

ax1.plot(r * 100, omega, color="#0A66C2", lw=2.2)
ax1.set_ylabel(r"$\omega(r)$ (rad/s)")
ax1.set_title(r"Disco puxado pelo fio: $\omega$ cresce quando $r$ diminui")
ax1.grid(alpha=0.3)

ax2.plot(r * 100, Iw, color="#C0392B", lw=2.2, label=r"$I\omega$")
ax2.axhline(l, color="#999999", ls="--", lw=1.2, label=r"$l$ (constante)")
ax2.set_xlabel("r (cm)")
ax2.set_ylabel(r"$I\omega$ (kg m$^2$/s)")
ax2.set_ylim(l * 0.9, l * 1.1)
ax2.legend(fontsize=9)
ax2.grid(alpha=0.3)

fig.tight_layout()
fig.savefig("resultado.png", dpi=150)
print("Grafico salvo em resultado.png")
