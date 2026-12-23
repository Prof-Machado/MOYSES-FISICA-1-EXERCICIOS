"""
Superelevacao de curvas: para uma curva de raio r com desnivel (angulo theta)
entre as margens, a velocidade ideal (sem precisar de atrito lateral) satisfaz

    tg(theta) = v^2 / (r*g)   =>   v = sqrt(r*g*tg(theta))

Plota v(theta) para alguns raios de curva tipicos, de theta = 1 a 45 graus.
"""
import numpy as np
import matplotlib.pyplot as plt

g = 9.8  # m/s^2
raios = [50, 100, 200]  # m
cores = ["#0A66C2", "#2E8B57", "#C0392B"]

theta_deg = np.linspace(1, 45, 300)
theta = np.radians(theta_deg)

fig, ax = plt.subplots(figsize=(6.5, 4.5))
for r, cor in zip(raios, cores):
    v = np.sqrt(r * g * np.tan(theta))
    v_kmh = v * 3.6
    ax.plot(theta_deg, v_kmh, color=cor, lw=2.2, label=f"r = {r} m")

ax.set_xlabel("θ (graus) — ângulo de superelevação")
ax.set_ylabel("v (km/h) — velocidade ideal da curva")
ax.set_title("Superelevação: v = √(r·g·tgθ)")
ax.set_xlim(0, 45)
ax.grid(alpha=0.3)
ax.legend(loc="upper left")
fig.tight_layout()
fig.savefig("resultado.png", dpi=150)

print("v(theta) = sqrt(r*g*tg(theta))")
for r in raios:
    print(f"  r = {r} m:")
    for th in (5, 10, 20, 30):
        v = np.sqrt(r * g * np.tan(np.radians(th)))
        print(f"    theta={th:3d} graus -> v = {v:.2f} m/s = {v*3.6:.1f} km/h")
