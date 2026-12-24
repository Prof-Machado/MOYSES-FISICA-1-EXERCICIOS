# **EXEMPLO 4.8 · PLANO INCLINADO COM ATRITO (EQUILÍBRIO)**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 4 (Os princípios da dinâmica), Seção 4.5 (Conservação do momento e 3ª lei de Newton), Exemplo 5, p.77.

## Enunciado

Um corpo de massa $m$ é colocado sobre um plano inclinado de ângulo $\theta$, cuja superfície é real (áspera), e permanece em equilíbrio desde que $\theta$ não seja excessivamente grande. Sobre o corpo atuam três forças: o peso $\mathbf{P}$, a reação normal $\mathbf{N}$ e uma força de atrito estático $\mathbf{T}$, tangencial ao plano. Determine a magnitude de $\mathbf{T}$ necessária para manter o equilíbrio, em função de $\theta$, e identifique a origem física dessa força.

## Solução

1. Já vimos (Exemplo 4.2) que, decompondo o peso $\mathbf{P}=m\mathbf{g}$ ao longo do plano, a componente tangencial que tenderia a fazer o corpo descer tem magnitude $P\sin\theta=mg\sin\theta$, e a componente normal tem magnitude $P\cos\theta=mg\cos\theta$.

2. No plano sem atrito (Exemplo 4.2), nada equilibrava a componente tangencial e o corpo acelerava. Aqui, a superfície é real e pode exercer, além da reação normal $\mathbf{N}$, uma força de atrito estático $\mathbf{T}$, tangencial ao plano.

3. Para o corpo permanecer em equilíbrio ($\mathbf{P}+\mathbf{N}+\mathbf{T}=0$), a força de atrito $\mathbf{T}$ deve ter sentido oposto ao da componente tangencial do peso (isto é, apontando para cima ao longo do plano) e magnitude exatamente igual a ela:

$$|\mathbf{T}|=P\sin\theta=mg\sin\theta$$

4. Analogamente, a reação normal equilibra a componente normal do peso:

$$N=P\cos\theta=mg\cos\theta$$

5. Fisicamente, $\mathbf{T}$ é a reação da superfície (áspera, como qualquer superfície real) à tendência do corpo de deslizar — reação a uma força $-\mathbf{T}$ que o corpo exerceria tangencialmente sobre o plano caso não houvesse atrito. É típico do atrito estático opor-se sempre ao movimento que ocorreria na sua ausência, sem necessariamente ter uma relação simples e universal com $N$ (essa relação — o coeficiente de atrito — é estudada mais adiante).

## Resultado

$$\boxed{|\mathbf{T}|=mg\sin\theta,\qquad N=mg\cos\theta}$$

![Resultado](resultado.png)

O gráfico mostra $T(\theta)/mg=\sin\theta$ e $N(\theta)/mg=\cos\theta$ para $\theta$ de $0°$ a $90°$: quanto mais inclinado o plano, mais atrito é exigido para o equilíbrio e menor é a reação normal disponível — por isso, a partir de certo ângulo (que depende do coeficiente de atrito máximo da superfície), o equilíbrio deixa de ser possível.

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
