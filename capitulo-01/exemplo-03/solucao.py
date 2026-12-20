"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Exemplo 1.7 · Datação radioativa pelo K40"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# --- dados da amostra (1 g de rocha) ---
T_half = 1.3e9          # anos, meia-vida do K40
NA = 6.02e23            # atomos/mol
m_K = 4.21e-2           # g de potassio (39+40) na amostra
m_Ar = 9.02e-7          # g de argonio-40 na amostra
M_K39, M_Ar40 = 39.10, 39.95
razao_K40_K39 = 1 / 8400       # abundancia relativa atual
fracao_K40_para_Ar = 0.12      # 12% do K40 decai para Ar40 (resto vira Ca40)

# atomos de K39 (praticamente todo o potassio da amostra)
N_K39 = (m_K / M_K39) * NA
# atomos de K40 hoje, pela abundancia relativa
N_K40_hoje = N_K39 * razao_K40_K39
# atomos de Ar40 hoje
N_Ar40_hoje = (m_Ar / M_Ar40) * NA
# todo K40 que decaiu (contando tambem o que virou Ca40)
N_K40_decaido = (1 / fracao_K40_para_Ar) * N_Ar40_hoje
# populacao inicial de K40
N0 = N_K40_decaido + N_K40_hoje

t = T_half * np.log2(N0 / N_K40_hoje)

print(f"N(K39)           = {N_K39:.3e} atomos")
print(f"N(K40) hoje       = {N_K40_hoje:.3e} atomos")
print(f"N(Ar40) hoje      = {N_Ar40_hoje:.3e} atomos")
print(f"N(K40) decaido    = {N_K40_decaido:.3e} atomos")
print(f"N0 (K40 inicial)  = {N0:.3e} atomos")
print(f"idade da amostra  = {t:.3e} anos")

# --- grafico da curva de decaimento N(t)/N0 = 2^(-t/T_half) ---
tempos = np.linspace(0, 3.5e9, 400)
fracao = 2 ** (-tempos / T_half)

fig, ax = plt.subplots(figsize=(7.5, 5))
ax.plot(tempos / 1e9, fracao, color="#0A66C2", lw=2,
        label=r"$N(t)/N_0 = 2^{-t/T_{1/2}}$")
ax.axhline(N_K40_hoje / N0, color="#888", ls="--", lw=1)
ax.axvline(t / 1e9, color="#888", ls="--", lw=1)
ax.plot([t / 1e9], [N_K40_hoje / N0], "o", color="#D62728", ms=8, zorder=5,
        label="amostra de rocha")
ax.set_xlabel("tempo (bilhões de anos)")
ax.set_ylabel(r"$N(t)/N_0$")
ax.set_title(r"Decaimento do $^{40}$K ($T_{1/2}=1{,}3\times10^{9}$ anos)")
ax.annotate(fr"$t \approx {t/1e9:.1f}\times10^{{9}}$ anos",
            xy=(t / 1e9, N_K40_hoje / N0), xytext=(t / 1e9 + 0.3, 0.6),
            fontsize=11, color="#D62728",
            arrowprops=dict(arrowstyle="->", color="#D62728"))
ax.legend()
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig("resultado.png", dpi=150, facecolor="white")
plt.close(fig)

# auto-checagem simples
assert abs(t - 1.7e9) / 1.7e9 < 0.05, "idade fora do esperado (~1,7e9 anos)"
