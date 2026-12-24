# **EXEMPLO 5.4 · PÊNDULO CÔNICO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5 (Aplicações das leis de Newton), Seção 5.3 (Exemplos de aplicação), Exemplo 4, p.92-93.

## Enunciado

Uma partícula de massa $m$, presa a um fio de comprimento $l$ cuja outra extremidade está fixa a um ponto $O'$, gira em movimento circular uniforme, descrevendo um círculo horizontal de raio $r$, de forma que o fio varre a superfície lateral de um cone de semi-abertura $\theta$ (com $\operatorname{sen}\theta=r/l$). Encontre o período $\tau$ do movimento e a tração do fio, ambos em função de $\theta$.

## Solução

1. As únicas forças sobre a partícula são o peso $m\mathbf{g}$ e a tração $\mathbf{T}$ do fio, dirigida ao longo do fio, em direção ao ponto fixo $O'$. A resultante $\mathbf{F}=m\mathbf{g}+\mathbf{T}$ precisa ser horizontal e apontar para o centro $O$ do círculo — é a força centrípeta do movimento circular uniforme.

2. Decomponho $\mathbf{T}$ em uma componente vertical, $T\cos\theta$, e uma componente horizontal, $T\sin\theta$ (dirigida para o eixo do cone). No equilíbrio vertical, a componente vertical de $\mathbf{T}$ cancela o peso:

$$T\cos\theta=mg\ \Longrightarrow\ T=\frac{mg}{\cos\theta}$$

3. A componente horizontal de $\mathbf{T}$ é inteiramente responsável pela aceleração centrípeta, de magnitude $\omega^2r$ (onde $\omega$ é a velocidade angular do movimento):

$$T\sin\theta=m\omega^2r$$

4. Dividindo essa equação pela do item 2, a tração se cancela e sobra uma relação só entre o ângulo e a velocidade angular:

$$\tan\theta=\frac{\omega^2r}{g}$$

5. Uso agora o vínculo geométrico $r=l\sin\theta$ para eliminar $r$:

$$\tan\theta=\frac{\omega^2l\sin\theta}{g}\ \Longrightarrow\ \frac{\sin\theta}{\cos\theta}=\frac{\omega^2l\sin\theta}{g}\ \Longrightarrow\ \omega^2=\frac{g}{l\cos\theta}$$

(o fator $\sin\theta$ se cancela dos dois lados, desde que $\theta\neq0$).

6. O período $\tau$ do movimento circular se relaciona à velocidade angular por $\tau=2\pi/\omega$, logo $\tau^2=4\pi^2/\omega^2$. Substituindo $\omega^2$ do item 5:

$$\tau^2=\frac{4\pi^2l\cos\theta}{g}\ \Longrightarrow\ \tau=2\pi\sqrt{\frac{l\cos\theta}{g}}$$

7. No limite $\theta\to0°$ (cone quase fechado, oscilação de amplitude muito pequena), $\cos\theta\to1$ e o período tende a $\tau_0=2\pi\sqrt{l/g}$ — exatamente o período do pêndulo simples de mesmo comprimento. À medida que $\theta$ cresce em direção a $90°$, o período cai, e a tração necessária para sustentar a partícula cresce sem limite (pois $\cos\theta\to0$).

## Resultado

$$\boxed{\tau=2\pi\sqrt{\frac{l\cos\theta}{g}}\ ,\qquad T=\frac{mg}{\cos\theta}}$$

![Resultado](resultado.png)

Para $l=1\text{ m}$ e $\theta=45°$ (com $\cos45°=\sqrt2/2$), o período vale $\tau\approx1{,}69\text{ s}$ — compatível com a estimativa de $\tau\approx1{,}7\text{ s}$ citada no livro para esse mesmo caso. O gráfico mostra $\tau(\theta)$ de $0°$ a $89°$, com a reta tracejada marcando o limite de pêndulo simples $\theta\to0°$.

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
