# **EXEMPLO 2.2 · DERIVADA DE UMA FUNÇÃO QUADRÁTICA GENÉRICA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 2 (Velocidade instantânea), exemplo do texto.

## Enunciado

Generalizando o exemplo anterior, considere uma lei horária quadrática qualquer, com $a$, $b$ e $c$ constantes:

$$x(t) = at^2+bt+c$$

Calcule a derivada $dx/dt$ num instante $t$ arbitrário, repetindo o procedimento do limite da razão incremental, mas agora sem atribuir valores numéricos às constantes.

## Solução

1. Calculo primeiro o valor da função num instante deslocado de $\Delta t$:

$$x(t+\Delta t) = a(t+\Delta t)^2+b(t+\Delta t)+c = a\!\left[t^2+2t\,\Delta t+(\Delta t)^2\right]+b(t+\Delta t)+c$$

2. Subtraio $x(t)$ para obter o incremento $\Delta x$; os termos $at^2$, $bt$ e $c$ se cancelam:

$$\Delta x = x(t+\Delta t)-x(t) = 2at\,\Delta t + a(\Delta t)^2 + b\,\Delta t$$

3. Divido pelo incremento de tempo $\Delta t$, obtendo a velocidade média no intervalo $[t,\,t+\Delta t]$:

$$\frac{\Delta x}{\Delta t} = 2at + a\,\Delta t + b$$

4. Tomo o limite $\Delta t\to0$: o termo $a\,\Delta t$ vai a zero e os demais, que não dependem de $\Delta t$, permanecem:

$$\frac{dx}{dt} = \lim_{\Delta t\to0}\left(2at+a\,\Delta t+b\right) = 2at+b$$

5. Como o instante $t$ usado na dedução é arbitrário, o resultado vale para qualquer ponto da trajetória — é a regra geral de derivação de uma função quadrática:

$$\boxed{\dfrac{dx}{dt} = 2at+b}$$

6. Esse cálculo também evidencia duas propriedades gerais da derivada, válidas para qualquer função: a derivada de uma constante é nula (o termo $c$ desaparece) e a derivada de uma soma de termos é a soma das derivadas de cada termo.

7. O exemplo anterior (queda livre, $x(t)=5t^2$) é um caso particular deste, com $a=5$, $b=0$, $c=0$. Substituindo na fórmula geral em $t=1$ s:

$$\left.\frac{dx}{dt}\right|_{t=1} = 2(5)(1)+0 = 10\ \text{m/s}$$

que reproduz exatamente o valor obtido antes pelo limite numérico das velocidades médias.

## Resultado

$$\frac{dx}{dt} = 2at+b$$

![Resultado](resultado.png)

## Observação

Este é um exemplo puramente simbólico — não há números específicos nem dados para recalcular. A imagem acima é apenas uma miniatura com o resultado; não há `solucao.py` nesta pasta.

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
