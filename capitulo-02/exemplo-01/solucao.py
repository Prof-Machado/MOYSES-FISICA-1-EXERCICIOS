"""
Velocidade instantanea na queda livre: x(t) = 5 t^2.
Recalcula as velocidades medias para t0=1s com Delta t = 1, 0,1 e 0,01 s
e mostra graficamente a secante se aproximando da tangente em t=1s.
"""
import numpy as np
import matplotlib.pyplot as plt


def x(t):
    return 5 * t**2


t0 = 1.0
deltas = [1.0, 0.1, 0.01]

print("Velocidades medias em torno de t0 = 1 s:")
for dt in deltas:
    v_antes = (x(t0) - x(t0 - dt)) / dt
    v_depois = (x(t0 + dt) - x(t0)) / dt
    print(f"  dt={dt:5.2f} s -> v(t0-dt->t0)={v_antes:7.4f} m/s | "
          f"v(t0->t0+dt)={v_depois:7.4f} m/s")

v_instantanea = 10.0  # dx/dt = 10 t, em t=1s -> 10 m/s
print(f"\nLimite (velocidade instantanea) em t=1s: v = {v_instantanea} m/s")

# --- grafico ---
t = np.linspace(0, 2, 400)
fig, ax = plt.subplots(figsize=(5.5, 4.5))
ax.plot(t, x(t), color="#0A66C2", lw=2.2, label=r"$x(t)=5t^2$")

cores = ["#999999", "#E07B00", "#C0392B"]
for dt, cor in zip(deltas, cores):
    t1, t2 = t0, t0 + dt
    secante_t = np.array([t1 - dt, t2])
    secante_x = x(t0) + ((x(t2) - x(t1)) / dt) * (secante_t - t1)
    ax.plot(secante_t, secante_x, color=cor, lw=1.1, ls="--",
            label=rf"secante $\Delta t={dt}$ s")

ax.plot(t0, x(t0), "ko", ms=5, zorder=5)
ax.set_xlabel("t (s)")
ax.set_ylabel("x (m)")
ax.set_title("Secantes aproximando a tangente em t = 1 s")
ax.legend(fontsize=8, loc="upper left")
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig("resultado.png", dpi=150)
print("\nGrafico salvo em resultado.png")
