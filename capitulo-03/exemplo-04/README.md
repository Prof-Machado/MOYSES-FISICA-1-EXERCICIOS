# **EXEMPLO 3.4 · MOVIMENTO CIRCULAR UNIFORMEMENTE ACELERADO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3 (Acelerações tangencial e normal), exemplo do texto.

## Enunciado

Define-se o movimento circular uniformemente acelerado como aquele em que a aceleração angular $\alpha=d^2\theta/dt^2$ é constante. Sendo $\omega_0$ e $\theta_0$ os valores da velocidade angular e do ângulo num instante inicial $t_0$, obtenha a lei horária angular $\theta(t)$, a velocidade angular instantânea $\omega(t)$ e a relação entre $\omega$, $\alpha$ e o deslocamento angular $\theta-\theta_0$ (sem referência explícita ao tempo).

## Solução

1. Esse problema é formalmente idêntico ao do movimento retilíneo uniformemente acelerado (MRUV): lá, a posição $x$, a velocidade $v=dx/dt$ e a aceleração constante $a=dv/dt$ desempenham o mesmo papel que, aqui, o ângulo $\theta$, a velocidade angular $\omega=d\theta/dt$ e a aceleração angular constante $\alpha=d\omega/dt$. Basta trocar $x\to\theta$, $v\to\omega$, $a\to\alpha$ nas fórmulas já conhecidas do MRUV.

2. No MRUV, integrando $a=dv/dt=\text{constante}$ uma vez no tempo, com condição inicial $v(t_0)=v_0$, obtém-se $v(t)=v_0+a(t-t_0)$. Pela analogia do passo 1, com $\omega(t_0)=\omega_0$:

$$\omega(t) = \omega_0 + \alpha(t-t_0)$$

3. Integrando novamente, agora $d\theta/dt=\omega(t)$, com condição inicial $\theta(t_0)=\theta_0$, obtém-se, por analogia com $x(t)=x_0+v_0(t-t_0)+\frac12a(t-t_0)^2$:

$$\theta(t) = \theta_0 + \omega_0(t-t_0) + \frac{1}{2}\alpha(t-t_0)^2$$

4. Para a relação entre $\omega$ e o deslocamento angular, sem o tempo explícito, parto de $\omega^2=[\omega_0+\alpha(t-t_0)]^2=\omega_0^2+2\omega_0\alpha(t-t_0)+\alpha^2(t-t_0)^2$ e reconheço, nos dois últimos termos, o dobro de $\alpha$ vezes a expressão $\omega_0(t-t_0)+\frac12\alpha(t-t_0)^2=\theta(t)-\theta_0$ do passo 3:

$$\omega^2 = \omega_0^2 + 2\alpha(\theta-\theta_0)$$

5. As três equações acima têm exatamente a mesma forma das equações horárias do MRUV, com a substituição $x\leftrightarrow\theta$, $v\leftrightarrow\omega$, $a\leftrightarrow\alpha$ — é um caso particular (direto) da analogia entre grandezas angulares e lineares.

## Resultado

$$\theta(t) = \theta_0 + \omega_0(t-t_0) + \frac{1}{2}\alpha(t-t_0)^2, \qquad \omega(t) = \omega_0+\alpha(t-t_0), \qquad \omega^2 = \omega_0^2+2\alpha(\theta-\theta_0)$$

![Resultado](resultado.png)

A imagem (com valores arbitrários de $\theta_0$, $\omega_0$ e $\alpha$, só para ilustrar) mostra $\theta(t)$ — uma parábola, como no MRUV — e $\omega(t)$ — uma reta — para um mesmo movimento circular uniformemente acelerado.

## Observação

Trata-se de uma dedução simbólica, por analogia direta com o movimento retilíneo uniformemente acelerado, sem números específicos do livro; por isso não há `solucao.py` nesta pasta — a imagem acima é apenas ilustrativa.

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
