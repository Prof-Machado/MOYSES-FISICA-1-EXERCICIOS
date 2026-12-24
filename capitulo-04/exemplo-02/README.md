# **EXEMPLO 4.2 · PLANO INCLINADO SEM ATRITO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 4 (Os princípios da dinâmica), Seção 4.4 (Discussão da 2ª lei), Exemplo 2, p.73.

## Enunciado

Uma partícula de massa $m$ é colocada sobre um plano inclinado, perfeitamente polido (sem atrito), que faz um ângulo $\theta$ com a horizontal. Sobre ela atuam a força-peso $\mathbf{P}=m\mathbf{g}$ e a reação de contato $\mathbf{N}$ do plano, que, na ausência de atrito, é puramente normal à superfície (sem componente tangencial). Encontre a magnitude da força resultante ao longo do plano e a aceleração da partícula em função de $\theta$.

## Solução

1. Decomponho a força-peso $\mathbf{P}$ em duas componentes: uma tangencial ao plano, de magnitude $P\sin\theta$, apontando para baixo ao longo da rampa; e uma normal ao plano, de magnitude $P\cos\theta$, apontando para dentro da superfície.

2. Como o plano é sem atrito, a reação de contato $\mathbf{N}$ é exatamente normal à superfície e cancela a componente normal do peso: $N=P\cos\theta$. Não há nenhuma força capaz de equilibrar a componente tangencial.

3. A força resultante sobre a partícula é então inteiramente tangencial ao plano, dirigida para baixo ao longo da rampa, com magnitude

$$F=P\sin\theta=mg\sin\theta$$

4. Pela 2ª lei de Newton, essa força resultante produz uma aceleração $a$ na mesma direção (ao longo do plano):

$$ma=mg\sin\theta\ \Longrightarrow\ a=g\sin\theta$$

5. O plano inclinado, portanto, atua como um "redutor" da aceleração da queda livre por um fator $\sin\theta$: quanto menor o ângulo, mais suave é a descida. No limite $\theta\to90°$ (plano vertical), recupera-se a queda livre, $a\to g$; no limite $\theta\to0°$ (plano horizontal), a aceleração se anula.

## Resultado

$$\boxed{a=g\sin\theta}$$

![Resultado](resultado.png)

O gráfico mostra $a(\theta)$ para $\theta$ variando de $0°$ a $90°$, com a reta tracejada marcando o valor-limite $g$ (queda livre).

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
