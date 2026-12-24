# **EXEMPLO 2.3 · O PROBLEMA INVERSO: RECUPERANDO A POSIÇÃO A PARTIR DA VELOCIDADE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 2 (O problema inverso), exemplo do texto.

## Enunciado

Dado que a velocidade $v(t)$ é a derivada da posição $x(t)$, o problema inverso consiste em: conhecendo $v(t)$, recuperar $x(t)$. Já se viu que somar as áreas de retângulos estreitos sob a curva $v\times t$, no limite em que a largura desses retângulos tende a zero, dá o deslocamento entre dois instantes — a chamada integral definida de $v(t)$.

Aplique essa ideia à velocidade do exemplo anterior,

$$v(t) = 2at+b$$

que é uma reta no gráfico $v\times t$, calculando a área sob ela como a área de um trapézio, e mostre que esse processo recupera a lei horária quadrática original.

## Solução

1. Entre dois instantes $t_1$ e $t_2$, a área sob a reta $v(t)=2at+b$ é a área do trapézio cujas bases são os valores da velocidade nos extremos,

$$v_1 = v(t_1) = 2at_1+b, \qquad v_2 = v(t_2) = 2at_2+b$$

e cuja altura é a duração do intervalo, $t_2-t_1$. A área do trapézio é a semi-soma das bases vezes a altura:

$$x(t_2)-x(t_1) = \text{Área} = \frac{1}{2}(v_1+v_2)(t_2-t_1)$$

2. Comparando essa expressão com a definição de velocidade média, $\bar v_{t_1\to t_2}=\dfrac{x(t_2)-x(t_1)}{t_2-t_1}$, concluo que, neste movimento de velocidade linear no tempo, a velocidade média num intervalo é simplesmente a média aritmética das velocidades nos extremos do intervalo:

$$\bar v_{t_1\to t_2} = \frac{1}{2}\left[v(t_1)+v(t_2)\right]$$

3. Substituo $v_1=2at_1+b$ e $v_2=2at_2+b$ na área do trapézio:

$$x(t_2)-x(t_1) = \frac{1}{2}\left[(2at_1+b)+(2at_2+b)\right](t_2-t_1) = \left[a(t_2+t_1)+b\right](t_2-t_1)$$

4. Distribuindo o produto, o termo $a(t_2+t_1)(t_2-t_1)=a(t_2^2-t_1^2)$, e fica

$$x(t_2)-x(t_1) = a(t_2^2-t_1^2)+b(t_2-t_1)$$

que é exatamente o deslocamento que se obteria derivando a lei horária quadrática original — a integração recuperou a informação de forma consistente com a derivação.

5. Para obter a lei horária completa (não apenas a diferença entre dois instantes), escolho $t_1=0$ como instante inicial e chamo $t_2=t$ um instante genérico qualquer. Chamando $x(0)=c$ o valor inicial da posição, a expressão do passo 4 vira

$$x(t) - x(0) = at^2+bt \quad\Longrightarrow\quad x(t) = at^2+bt+c$$

6. Esse é precisamente o ponto de partida do exemplo anterior: dada apenas a velocidade $v(t)=2at+b$ e o valor inicial $x(0)=c$, o processo de integração (somar áreas sob a curva $v\times t$ no limite de subdivisões cada vez mais finas) permite reconstruir toda a lei horária $x(t)=at^2+bt+c$ — o inverso exato da derivação feita no exemplo anterior.

## Resultado

$$x(t) = at^2+bt+c$$

![Resultado](resultado.png)

A imagem (com valores arbitrários de $a$ e $b$ só para ilustrar) mostra a área sombreada sob a reta $v(t)=2at+b$ entre dois instantes $t_1$ e $t_2$ — essa área é exatamente o deslocamento $x(t_2)-x(t_1)$.

## Observação

Trata-se de uma dedução simbólica (sem números específicos do livro); a imagem acima é apenas ilustrativa, por isso não há `solucao.py` nesta pasta.

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
