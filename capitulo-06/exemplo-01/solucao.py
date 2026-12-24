"""
Bola largada em queda livre de uma altura z0, que ao bater no chao sofre uma
colisao perfeitamente elastica (a velocidade apenas se inverte, de v para -v)
e volta a subir ate a mesma altura z0, oscilando indefinidamente entre o
ponto mais alto (energia puramente potencial) e o ponto mais baixo (energia
puramente cinetica).

Um ciclo completo (descida + subida) dura 2*t1, com t1 = sqrt(2*z0/g) o
tempo de queda livre de z0 ate o chao. A trajetoria e periodica, repetindo
esse ciclo; para plotar varias repeticoes, basta trabalhar com a fase
tau = t mod (2*t1).
"""
import numpy as np
import matplotlib.pyplot as plt

m = 0.2      # kg, massa da bola
g = 9.8      # m/s^2
z0 = 5.0     # m, altura inicial de lancamento

t1 = np.sqrt(2 * z0 / g)  # tempo de queda de z0 ate o chao
T_ciclo = 2 * t1

t = np.linspace(0, 3 * T_ciclo, 2000)
tau = np.mod(t, T_ciclo)

# descida (tau <= t1): queda livre a partir do repouso em z0
# subida (tau > t1): espelho temporal da descida, com s = T_ciclo - tau
s = np.where(tau <= t1, tau, T_ciclo - tau)
z = z0 - 0.5 * g * s**2
v_mag = g * s  # módulo da velocidade (sinal não importa para a energia)

U = m * g * z
T_cin = 0.5 * m * v_mag**2
E = U + T_cin

fig, ax = plt.subplots(figsize=(7, 4.5))
ax.plot(t, T_cin, color="#C0392B", lw=2, label="Energia cinética T(t)")
ax.plot(t, U, color="#0A66C2", lw=2, label="Energia potencial U(t)")
ax.plot(t, E, color="#2E7D32", lw=1.5, ls="--", label="Energia total E = T + U")
ax.set_xlabel("t (s)")
ax.set_ylabel("Energia (J)")
ax.set_title(f"Bola quicando elasticamente (z0={z0:.0f} m): T e U trocam de fase, E é constante")
ax.legend(loc="center right")
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig("resultado.png", dpi=150)

print(f"t1 (queda de z0 ate o chao) = {t1:.4f} s")
print(f"E total = m g z0 = {m * g * z0:.4f} J (constante ao longo do movimento)")
print(f"max T (no chao) = {0.5 * m * (g * t1)**2:.4f} J")
print(f"max U (no topo) = {m * g * z0:.4f} J")
