# **EXEMPLO 5.5 · SUPERELEVAÇÃO DE CURVAS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5 (Aplicações das leis de Newton), Seção 5.3 (Exemplos de aplicação), Exemplo 5, p.93-94.

## Enunciado

Um carro percorre, com velocidade $v$, uma curva de raio de curvatura $r$ numa estrada. Para que a força centrípeta necessária seja fornecida sem depender do atrito entre os pneus e o asfalto, constrói-se um desnível entre as margens externa e interna da pista, de modo que a superfície faça um ângulo $\theta$ com a horizontal (superelevação). Determine a velocidade ideal $v$ com que a curva deve ser percorrida, em função de $\theta$ e $r$, para que a reação normal da pista baste para produzir a força centrípeta, sem exigir atrito lateral.

## Solução

1. Sobre o carro atuam apenas duas forças: o peso $m\mathbf{g}$ (vertical, para baixo) e a reação normal $\mathbf{N}$ da pista (perpendicular à superfície inclinada, já que estou supondo que não há necessidade de atrito lateral). A resultante dessas duas forças deve ser a força centrípeta, horizontal, dirigida para o centro da curva:

$$\mathbf{F}=m\mathbf{g}+\mathbf{N},\qquad F=\frac{mv^2}{r}$$

2. Decomponho $\mathbf{N}$ em uma componente horizontal, $N\sin\theta$, e uma componente vertical, $N\cos\theta$. Aplico a 2ª lei de Newton nas duas direções:

$$\text{horizontal: } N\sin\theta=\frac{mv^2}{r}$$

$$\text{vertical: } N\cos\theta-mg=0\ \Longrightarrow\ N\cos\theta=mg$$

3. Divido a primeira equação pela segunda. O fator $N$ se cancela, restando uma relação direta entre o ângulo de superelevação, o raio da curva e a velocidade:

$$\tan\theta=\frac{v^2}{rg}$$

4. Isolando $v$:

$$v^2=rg\tan\theta\ \Longrightarrow\ v=\sqrt{rg\tan\theta}$$

5. Essa é a velocidade ideal da curva para um dado desnível $\theta$: nela, a força centrípeta inteira vem da componente horizontal da reação normal, sem qualquer contribuição do atrito. Note a semelhança estrutural com a relação do pêndulo cônico (Exemplo 5.4): nos dois casos, a tangente do ângulo de inclinação é proporcional ao quadrado da velocidade (linear ou angular) e inversamente proporcional a uma distância característica do movimento ($r$ aqui, $l$ lá).

6. Se o carro trafegar mais rápido que essa velocidade ideal, a força centrípeta extra só pode vir do atrito entre os pneus e a pista (reação tangencial); ultrapassado o limite do atrito estático disponível, o carro derrapa radialmente para fora da curva. Quanto menor o ângulo $\theta$ de superelevação, menor é a velocidade que já basta para provocar essa derrapagem.

## Resultado

$$\boxed{v=\sqrt{rg\tan\theta}}$$

![Resultado](resultado.png)

O gráfico mostra $v(\theta)$, em km/h, para três raios de curva típicos ($r=50$, $100$ e $200\text{ m}$), com $\theta$ variando de $1°$ a $45°$: a velocidade ideal cresce em proporção direta com a raiz do raio da curva, para um mesmo ângulo.

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
