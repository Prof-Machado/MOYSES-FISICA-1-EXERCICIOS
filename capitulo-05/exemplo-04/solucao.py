"""
Pendulo conico: particula de massa m presa a um fio de comprimento l, girando
em movimento circular uniforme com o fio descrevendo um cone de semi-abertura
theta. Decompondo peso + tensao e igualando a resultante a forca centripeta,
chega-se a

    tau = 2*pi*sqrt(l*cos(theta)/g)     (periodo)
    T   = m*g/cos(theta)                (tensao do fio)

Plota tau(theta) para um fio de comprimento l fixo, para theta de 1 a 89 graus.
"""
import numpy as np
import matplotlib.pyplot as plt

g = 9.8  # m/s^2
l = 1.0  # m

theta_deg = np.linspace(1, 89, 300)
theta = np.radians(theta_deg)
tau = 2 * np.pi * np.sqrt(l * np.cos(theta) / g)

tau0 = 2 * np.pi * np.sqrt(l / g)  # limite theta -> 0 (pendulo simples)

fig, ax = plt.subplots(figsize=(6.5, 4.5))
ax.plot(theta_deg, tau, color="#0A66C2", lw=2.2)
ax.axhline(tau0, color="#C0392B", ls="--", lw=1.2,
           label=f"τ(θ→0°) = 2π√(l/g) = {tau0:.3f} s")
th45 = np.radians(45)
tau45 = 2 * np.pi * np.sqrt(l * np.cos(th45) / g)
ax.plot([45], [tau45], "o", color="#C0392B", zorder=5)
ax.annotate(f"θ=45°: τ={tau45:.3f} s",
            xy=(45, tau45), xytext=(50, tau45 + 0.25),
            arrowprops=dict(arrowstyle="->", color="gray"))
ax.set_xlabel("θ (graus) — semi-abertura do cone")
ax.set_ylabel("τ (s) — período")
ax.set_title(f"Pêndulo cônico (l = {l} m): τ(θ) = 2π√(l·cosθ/g)")
ax.set_xlim(0, 89)
ax.grid(alpha=0.3)
ax.legend(loc="lower left")
fig.tight_layout()
fig.savefig("resultado.png", dpi=150)

print(f"l = {l} m, g = {g} m/s^2")
for th in (0, 30, 45, 60, 80):
    t = 2 * np.pi * np.sqrt(l * np.cos(np.radians(th)) / g) if th > 0 else tau0
    T_tension = 1.0 * g / np.cos(np.radians(th)) if th < 89 else float("inf")
    print(f"  theta={th:3d} graus -> tau = {t:.4f} s, T/m = {T_tension:.4f} N/kg")
