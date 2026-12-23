"""
Plano inclinado com atrito, particula em equilibrio: a forca de atrito
estatico T equilibra a componente tangencial do peso, |T| = mg*sen(theta),
enquanto a normal N equilibra a componente normal, N = mg*cos(theta). Plota
T(theta) e N(theta) (em unidades de mg) para theta de 0 a 90 graus, mostrando
como o atrito necessario cresce enquanto a normal diminui.
"""
import numpy as np
import matplotlib.pyplot as plt

theta_deg = np.linspace(0, 90, 300)
th = np.radians(theta_deg)
T_over_mg = np.sin(th)   # |T|/(mg)
N_over_mg = np.cos(th)   # N/(mg)

fig, ax = plt.subplots(figsize=(6.5, 4.5))
ax.plot(theta_deg, T_over_mg, color="#C0392B", lw=2.2, label="|T|/(mg) = sen(θ)  — atrito estático")
ax.plot(theta_deg, N_over_mg, color="#0A66C2", lw=2.2, label="N/(mg) = cos(θ)  — reação normal")
ax.axvline(45, color="gray", ls=":", lw=1)
ax.annotate("θ=45°: T=N", xy=(45, np.sin(np.radians(45))),
            xytext=(50, 0.85), arrowprops=dict(arrowstyle="->", color="gray"))
ax.set_xlabel("θ (graus) — ângulo de inclinação do plano")
ax.set_ylabel("força / (mg)")
ax.set_title("Plano inclinado com atrito (equilíbrio): T(θ) e N(θ)")
ax.set_xlim(0, 90)
ax.set_ylim(0, 1.05)
ax.grid(alpha=0.3)
ax.legend(loc="center left")
fig.tight_layout()
fig.savefig("resultado.png", dpi=150)

print("|T|/(mg) = sen(theta), N/(mg) = cos(theta)")
for t in (0, 15, 30, 45, 60, 75):
    print(f"  theta={t:3d} graus -> T/mg = {np.sin(np.radians(t)):.4f}, N/mg = {np.cos(np.radians(t)):.4f}")
print("\nGrafico salvo em resultado.png")
