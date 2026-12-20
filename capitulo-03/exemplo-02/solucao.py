"""
Queda livre de um feixe atomico de cesio (experiencia de Estermann, Simpson e
Stern, 1947): o feixe percorre uma distancia horizontal L com velocidade v
praticamente constante, enquanto cai sob a gravidade. Calcula o tempo de voo
e a queda vertical, e plota a trajetoria (parabola bastante achatada).
"""
import numpy as np
import matplotlib.pyplot as plt

v = 300.0   # m/s, velocidade horizontal do feixe
L = 2.0     # m, comprimento do tubo (distancia horizontal percorrida)
g = 9.8     # m/s^2

t_voo = L / v
queda = 0.5 * g * t_voo**2

print(f"Tempo de voo: t = L/v = {t_voo:.6f} s = {1/t_voo:.0f} s^-1 -> t = 1/{1/t_voo:.0f} s")
print(f"Queda vertical: h = 0.5*g*t^2 = {queda:.6e} m ~= {queda*1000:.3f} mm")

# --- grafico: trajetoria horizontal x vertical (queda) ---
t = np.linspace(0, t_voo, 300)
x = v * t
y = -0.5 * g * t**2

fig, ax = plt.subplots(figsize=(7, 3))
ax.plot(x, y * 1000, color="#0A66C2", lw=2.2)  # queda em mm para ficar visivel
ax.plot([0, L], [0, -queda * 1000], "o", color="#C0392B", zorder=5)
ax.annotate(f"queda = {queda*1000:.3f} mm", xy=(L, -queda * 1000),
            xytext=(L * 0.55, -queda * 1000 * 1.6),
            arrowprops=dict(arrowstyle="->", color="gray"))
ax.set_xlabel("x (m) — direção do feixe")
ax.set_ylabel("y (mm) — queda vertical")
ax.set_title("Trajetória do feixe atômico de césio (fora de escala em y)")
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig("resultado.png", dpi=150)
print("\nGrafico salvo em resultado.png")
