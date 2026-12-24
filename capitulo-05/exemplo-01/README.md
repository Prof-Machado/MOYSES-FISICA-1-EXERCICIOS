# **EXEMPLO 5.1 · BLOCO SOBRE PLANO COM ATRITO, PUXADO EM ÂNGULO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5 (Aplicações das leis de Newton), Seção 5.3 (Exemplos de aplicação), Exemplo 1, p.89-90.

## Enunciado

Um bloco de peso $P$ está apoiado sobre um plano horizontal áspero, com coeficiente de atrito estático $\mu_e$. Uma corda de massa desprezível, presa ao bloco, é puxada com uma força $\mathbf{F}$ que faz um ângulo $\theta$ com o plano. Determine o módulo $F$ necessário para que o bloco esteja na iminência de escorregar, em função de $\theta$, $P$ e $\mu_e$, e mostre que existe um ângulo em que esse valor é o menor possível.

## Solução

1. Isolo o bloco e adoto eixos cartesianos com $Ox$ horizontal (sentido do movimento iminente) e $Oy$ vertical. As forças sobre o bloco são o peso $\mathbf{P}$, a reação normal $\mathbf{N}$, a força de atrito estático $\mathbf{F}_a$ (tangencial, oposta à tendência de movimento) e a força aplicada $\mathbf{F}$, de componentes $F\cos\theta$ (horizontal) e $F\sin\theta$ (vertical, para cima).

2. Na direção $y$ o bloco permanece em equilíbrio vertical, com $N$ dirigido sempre para cima:

$$N+F\sin\theta-P=0\ \Longrightarrow\ N=P-F\sin\theta$$

3. Na direção $x$, na iminência de escorregar a força de atrito atinge seu valor máximo, $F_a=\mu_e N$, e o equilíbrio horizontal exige

$$F\cos\theta-F_a=0\ \Longrightarrow\ F\cos\theta=\mu_e N=\mu_e\left(P-F\sin\theta\right)$$

4. Isolando $F$ nessa equação:

$$F\cos\theta+\mu_e F\sin\theta=\mu_e P\ \Longrightarrow\ F=\frac{\mu_e P}{\cos\theta+\mu_e\sin\theta}$$

5. Introduzo o ângulo crítico de atrito $\theta_e$, definido por $\mu_e=\tan\theta_e$. Substituindo e usando a identidade da soma de arcos ($\cos\theta\cos\theta_e+\sin\theta\sin\theta_e=\cos(\theta-\theta_e)$), o denominador se reescreve como $\cos\theta_e\left[\cos\theta\cos\theta_e+\sin\theta\sin\theta_e\right]/\cos\theta_e$, o que leva à forma compacta

$$F=\frac{P\sin\theta_e}{\cos(\theta-\theta_e)}$$

6. Como $\cos(\theta-\theta_e)\le1$, com igualdade exatamente quando $\theta=\theta_e$, o denominador é máximo (e portanto $F$ é mínimo) quando o ângulo de aplicação da força coincide com o ângulo crítico de atrito. O valor mínimo é

$$F_{\min}=P\sin\theta_e$$

7. Fisicamente, isso significa que não vale a pena puxar a corda rente ao chão ($\theta=0$, onde $F=\mu_e P$) nem quase na vertical ($\theta$ próximo de $90°$, onde $F\to P/\cos\theta_e\cdot$ algo maior): existe um ângulo ótimo, igual a $\theta_e$, que ao mesmo tempo reduz a reação normal (e logo o atrito) e aproveita melhor a componente horizontal da força aplicada.

## Resultado

$$\boxed{F=\frac{P\sin\theta_e}{\cos(\theta-\theta_e)},\qquad F_{\min}=P\sin\theta_e\ \text{em}\ \theta=\theta_e}$$

![Resultado](resultado.png)

O gráfico mostra $F/P$ em função de $\theta$ para um bloco com $\theta_e=30°$ (ou seja, $\mu_e=\tan30°\approx0{,}577$), com o ponto de mínimo destacado exatamente em $\theta=\theta_e$.

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
