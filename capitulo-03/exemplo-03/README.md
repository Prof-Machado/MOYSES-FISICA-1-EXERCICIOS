# **EXEMPLO 3.3 · ACELERAÇÃO CENTRÍPETA DA LUA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3 (Movimento circular uniforme), exemplo do texto.

## Enunciado

Supondo a órbita da Lua em torno da Terra circular (boa aproximação), com raio $r\approx3,8\times10^8$ m e período de revolução (mês lunar) $T\approx27,3$ dias, calcule a aceleração centrípeta da Lua e compare-a com a aceleração da gravidade na superfície da Terra.

## Solução

1. Num movimento circular uniforme de raio $r$ e velocidade angular $\omega$, a aceleração tem módulo

$$|\mathbf{a}| = \omega^2 r = \frac{v^2}{r}$$

e aponta sempre para o centro do círculo (por isso é chamada aceleração centrípeta).

2. A velocidade angular se relaciona com o período $T$ (tempo de uma volta completa, $2\pi$ radianos) por

$$\omega = \frac{2\pi}{T}$$

3. Substituindo na expressão do módulo da aceleração:

$$|\mathbf{a}| = \left(\frac{2\pi}{T}\right)^2 r = \frac{4\pi^2 r}{T^2}$$

4. Converto o período para segundos: $T\approx27,3$ dias $\times\,86\,400$ s/dia $\approx2,4\times10^6$ s. Substituindo esse valor e $r\approx3,8\times10^8$ m:

$$|\mathbf{a}| = \frac{4\pi^2\times3,8\times10^8}{(2,4\times10^6)^2}\ \text{m/s}^2 \approx 2,7\times10^{-3}\ \text{m/s}^2$$

5. Comparo com a aceleração da gravidade na superfície da Terra, $g\approx9,8\ \text{m/s}^2$:

$$\frac{|\mathbf{a}|}{g} \approx \frac{2,7\times10^{-3}}{9,8} \approx \frac{1}{3600}$$

6. Esse resultado é historicamente notável: Newton observou que $1/3600=(1/60)^2$, e que o raio da órbita lunar é cerca de $60$ vezes o raio da Terra — foi um dos indícios que o levaram a propor que a gravidade decai com o inverso do quadrado da distância, já que a aceleração centrípeta da Lua é justamente $g$ dividida pelo quadrado dessa razão de distâncias.

## Resultado

$$|\mathbf{a}| \approx 2,7\times10^{-3}\ \text{m/s}^2, \qquad \frac{|\mathbf{a}|}{g} \approx \frac{1}{3600}$$

![Resultado](resultado.png)

O gráfico (em escala logarítmica, já que os dois valores diferem por mais de três ordens de grandeza) compara a aceleração centrípeta da Lua com a aceleração da gravidade na superfície terrestre.

## Observação

O resultado final é um número único (uma razão adimensional), sem trajetória ou curva a plotar; por isso não há `solucao.py` nesta pasta — a imagem acima é apenas um gráfico comparativo ilustrativo.

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
