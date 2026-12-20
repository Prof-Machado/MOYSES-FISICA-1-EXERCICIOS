"""
Freada uniforme de um carro: a velocidade cai de 60 km/h para 30 km/h em 5 s.
Calcula a aceleracao, a distancia extra ate parar e o tempo extra, e plota
v(t) e x(t) com os instantes de frenagem marcados.
"""
import numpy as np
import matplotlib.pyplot as plt

kmh_to_ms = 1000 / 3600
v0 = 60 * kmh_to_ms   # m/s, instante t=0
v1 = 30 * kmh_to_ms   # m/s, instante t=5s
t1 = 5.0              # s

a = (v1 - v0) / t1
print(f"v0 = {v0:.4f} m/s, v1 = {v1:.4f} m/s")
print(f"Aceleracao de frenagem: a = {a:.4f} m/s^2")

# distancia extra ate parar (de v1 ate v=0), usando v^2 = v1^2 + 2a(x-x0)
dx_extra = (0 - v1**2) / (2 * a)
# tempo extra ate parar, usando v = v1 + a(t-t1)
dt_extra = (0 - v1) / a

print(f"Distancia extra ate parar: {dx_extra:.4f} m")
print(f"Tempo extra ate parar: {dt_extra:.4f} s")

# --- grafico ---
t_total = t1 + dt_extra
t = np.linspace(0, t_total, 400)
v = np.where(t <= t1, v0 + a * t, v1 + a * (t - t1))
x = np.where(t <= t1, v0 * t + 0.5 * a * t**2,
             (v0 * t1 + 0.5 * a * t1**2) + v1 * (t - t1) + 0.5 * a * (t - t1)**2)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 4))

ax1.plot(t, v, color="#0A66C2", lw=2.2)
ax1.plot([0, t1, t_total], [v0, v1, 0], "o", color="#C0392B", zorder=5)
ax1.axvline(t1, color="gray", ls="--", lw=0.8)
ax1.set_xlabel("t (s)")
ax1.set_ylabel("v (m/s)")
ax1.set_title("Velocidade durante a freada")
ax1.grid(alpha=0.3)

ax2.plot(t, x, color="#0A66C2", lw=2.2)
ax2.plot([0, t1, t_total], [0, v0 * t1 + 0.5 * a * t1**2,
         (v0 * t1 + 0.5 * a * t1**2) + dx_extra], "o", color="#C0392B", zorder=5)
ax2.axvline(t1, color="gray", ls="--", lw=0.8)
ax2.set_xlabel("t (s)")
ax2.set_ylabel("x (m)")
ax2.set_title("Posição durante a freada")
ax2.grid(alpha=0.3)

fig.tight_layout()
fig.savefig("resultado.png", dpi=150)
print("\nGrafico salvo em resultado.png")
