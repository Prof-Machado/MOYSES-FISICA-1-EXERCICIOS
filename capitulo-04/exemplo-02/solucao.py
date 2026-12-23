"""
Plano inclinado sem atrito: decompondo a forca-peso P = mg ao longo do plano e
na direcao normal, a reacao de contato N cancela a componente normal e sobra
apenas a componente tangencial, que acelera a particula com a = g*sen(theta).
Plota a(theta) para theta de 0 a 90 graus, junto com o caso limite (queda
livre, theta = 90) e o caso de equilibrio (theta = 0).
"""
import numpy as np
import matplotlib.pyplot as plt

g = 9.8  # m/s^2

theta_deg = np.linspace(0, 90, 300)
a = g * np.sin(np.radians(theta_deg))

fig, ax = plt.subplots(figsize=(6.5, 4.5))
ax.plot(theta_deg, a, color="#0A66C2", lw=2.2)
ax.axhline(g, color="#C0392B", ls="--", lw=1.2, label=f"g = {g} m/s² (queda livre, θ=90°)")
ax.plot([30], [g * np.sin(np.radians(30))], "o", color="#C0392B", zorder=5)
ax.annotate(f"θ=30°: a={g*np.sin(np.radians(30)):.2f} m/s²",
            xy=(30, g * np.sin(np.radians(30))),
            xytext=(35, g * np.sin(np.radians(30)) - 1.8),
            arrowprops=dict(arrowstyle="->", color="gray"))
ax.set_xlabel("θ (graus) — ângulo de inclinação do plano")
ax.set_ylabel("a (m/s²) — aceleração ao longo do plano")
ax.set_title("Plano inclinado sem atrito: a(θ) = g·sen(θ)")
ax.set_xlim(0, 90)
ax.set_ylim(0, g * 1.05)
ax.grid(alpha=0.3)
ax.legend(loc="upper left")
fig.tight_layout()
fig.savefig("resultado.png", dpi=150)

print("a(theta) = g*sen(theta)")
for th in (0, 30, 45, 60, 90):
    print(f"  theta={th:3d} graus -> a = {g*np.sin(np.radians(th)):.4f} m/s^2")
print("\nGrafico salvo em resultado.png")
