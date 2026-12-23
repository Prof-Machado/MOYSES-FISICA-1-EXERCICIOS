"""
Bloco sobre plano horizontal com atrito, puxado por uma corda que faz um
angulo theta com o plano. Isolando o bloco e aplicando a 2a lei nos eixos
x (horizontal) e y (vertical), junto com a lei do atrito estatico
F_a = mu_e * N, chega-se a F/P em funcao de theta e do angulo critico
theta_e (onde mu_e = tg(theta_e)):

    F/P = sen(theta_e) / cos(theta - theta_e)

Plota F/P vs theta e marca o minimo exatamente em theta = theta_e.
"""
import numpy as np
import matplotlib.pyplot as plt

theta_e_deg = 30.0  # angulo critico de atrito estatico (mu_e = tg 30 graus)
theta_e = np.radians(theta_e_deg)

theta_deg = np.linspace(theta_e_deg, 89, 300)
theta = np.radians(theta_deg)
F_over_P = np.sin(theta_e) / np.cos(theta - theta_e)

F_min = np.sin(theta_e)  # valor de F/P em theta = theta_e

fig, ax = plt.subplots(figsize=(6.5, 4.5))
ax.plot(theta_deg, F_over_P, color="#0A66C2", lw=2.2)
ax.plot([theta_e_deg], [F_min], "o", color="#C0392B", zorder=5)
ax.annotate(f"mínimo em θ=θₑ={theta_e_deg:.0f}°\nF/P={F_min:.3f}",
            xy=(theta_e_deg, F_min),
            xytext=(theta_e_deg + 15, F_min + 0.15),
            arrowprops=dict(arrowstyle="->", color="gray"))
ax.set_xlabel("θ (graus) — ângulo da força com o plano")
ax.set_ylabel("F/P")
ax.set_title("Bloco sobre plano com atrito: F/P = sen(θₑ)/cos(θ−θₑ)")
ax.set_xlim(theta_e_deg, 89)
ax.set_ylim(0, 2.0)
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig("resultado.png", dpi=150)

print(f"theta_e = {theta_e_deg} graus -> mu_e = tg(theta_e) = {np.tan(theta_e):.4f}")
print(f"F/P minimo = sen(theta_e) = {F_min:.4f}, atingido em theta = theta_e")
for th in (30, 45, 60, 80):
    val = np.sin(theta_e) / np.cos(np.radians(th) - theta_e)
    print(f"  theta={th:3d} graus -> F/P = {val:.4f}")
