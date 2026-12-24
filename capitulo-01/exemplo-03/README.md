# **EXEMPLO 1.3 · DATAÇÃO RADIOATIVA PELO POTÁSSIO-40**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 1 (Medida de tempo), exemplo do texto.

## Enunciado

Um dos métodos de datação geológica usa o isótopo radioativo potássio-40 ($^{40}\text{K}$), que se desintegra de duas formas simultâneas e em proporções fixas: 12% dos átomos viram argônio-40 ($^{40}\text{Ar}$, gás nobre que fica retido na rocha) e os 88% restantes viram cálcio-40 (que não serve para a datação, pois forma compostos químicos e não fica retido). A meia-vida do $^{40}\text{K}$ é $T_{1/2}=1,3\times10^{9}$ anos. A abundância relativa atual de potássio é de 1 átomo de $^{40}\text{K}$ para cada 8.400 átomos do isótopo estável $^{39}\text{K}$.

A análise química de 1 g de uma amostra de rocha revelou 4,21×10⁻² g de potássio (somando os isótopos 39 e 40) e 9,02×10⁻⁷ g de argônio-40. Determine a idade da amostra.

## Solução

1. Com o número de Avogadro $N_A=6,02\times10^{23}$ átomos/mol e as massas atômicas $M(^{39}\text{K})=39,10$ e $M(^{40}\text{Ar})=39,95$, calculo o número de átomos de potássio-39 (praticamente todo o potássio da amostra, já que o $^{40}\text{K}$ é uma fração ínfima):

$$N(^{39}\text{K}) = \frac{4,21\times10^{-2}}{39,10}\,N_A \approx 6,48\times10^{20}\ \text{átomos}$$

2. Usando a abundância relativa atual, o número de átomos de $^{40}\text{K}$ presentes hoje na amostra é

$$N(t) = \frac{N(^{39}\text{K})}{8.400} \approx 7,71\times10^{16}\ \text{átomos}$$

3. O número de átomos de argônio-40 hoje na amostra é

$$N(^{40}\text{Ar}) = \frac{9,02\times10^{-7}}{39,95}\,N_A \approx 1,36\times10^{16}\ \text{átomos}$$

4. Todo esse argônio veio da desintegração do $^{40}\text{K}$, mas só 12% das desintegrações produzem argônio (as outras 88% produzem cálcio). Logo, o número total de átomos de $^{40}\text{K}$ que já se desintegraram é

$$N_{\text{desintegrado}} = \frac{100}{12}\,N(^{40}\text{Ar}) \approx 1,13\times10^{17}\ \text{átomos}$$

5. A população inicial de $^{40}\text{K}$ na amostra, no instante em que a rocha se solidificou, é a soma do que ainda existe com o que já se desintegrou:

$$N_0 = N_{\text{desintegrado}} + N(t) \approx 1,90\times10^{17}\ \text{átomos}$$

6. A lei de decaimento radioativo dá $N(t) = N_0\,2^{-t/T_{1/2}}$, de onde se isola o tempo decorrido:

$$t = T_{1/2}\,\log_2\!\left(\frac{N_0}{N(t)}\right) = 1,3\times10^{9}\times\log_2\!\left(\frac{1,90\times10^{17}}{7,71\times10^{16}}\right)\ \text{anos}$$

7. Calculando o logaritmo ($\log_2 2,46 \approx 1,30$):

$$t \approx 1,3\times10^{9}\times1,30\ \text{anos} \approx 1,7\times10^{9}\ \text{anos}$$

## Resultado

$$t \approx 1,7\times10^{9}\ \text{anos}$$

![Resultado](resultado.png)

A curva mostra a fração $N(t)/N_0$ de $^{40}\text{K}$ restante ao longo do tempo; o ponto vermelho marca a amostra analisada, na fração $N(t)/N_0\approx0,41$ correspondente a $t\approx1,7\times10^9$ anos.

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
