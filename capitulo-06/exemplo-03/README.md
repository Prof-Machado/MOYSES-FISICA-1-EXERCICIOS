# **EXEMPLO 6.3 · O POTENCIAL DE LENNARD-JONES**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 6 (Trabalho e Energia Mecânica), Seção 6.5 (Discussão qualitativa do movimento unidimensional), Exemplo, p.119-120.

## Enunciado

Dois átomos de uma molécula diatômica interagem ao longo de uma única reta, de modo que o problema pode ser tratado como unidimensional, com $x$ a distância interatômica ($x\ge0$). Essa interação é conservativa e Lennard-Jones propôs para ela a energia potencial

$$U(x) = D\left[\left(\frac{a}{x}\right)^{12} - 2\left(\frac{a}{x}\right)^{6}\right]$$

onde $a$ (dimensão de distância) e $D$ (dimensão de energia) são parâmetros positivos. Obtenha a força correspondente, mostre que $x=a$ é a posição de equilíbrio, e identifique o significado físico de $D$.

## Solução

1. Como a interação é conservativa e o movimento é unidimensional, a força se relaciona com a energia potencial por $F(x) = -\dfrac{dU}{dx}$.

2. Derivo $U(x)$ termo a termo, usando $\dfrac{d}{dx}(x^{-n}) = -nx^{-(n+1)}$:

$$\frac{dU}{dx} = D\left[-12\,a^{12}x^{-13} + 12\,a^{6}x^{-7}\right] = \frac{12D}{a}\left[\left(\frac{a}{x}\right)^{13} - \left(\frac{a}{x}\right)^{7}\right]$$

3. Invertendo o sinal, obtenho a força entre os átomos:

$$F(x) = -\frac{dU}{dx} = \frac{12D}{a}\left[\left(\frac{a}{x}\right)^{13} - \left(\frac{a}{x}\right)^{7}\right]$$

4. Procuro os pontos de equilíbrio, onde $F(x)=0$, ou seja $(a/x)^{13}=(a/x)^7$. Como $x>0$, isso só ocorre quando $a/x=1$, isto é, $x=a$. Logo $x=a$ é a (única) posição de equilíbrio do sistema, correspondente à distância de repouso ("raio") da molécula diatômica.

5. Para classificar esse equilíbrio, observo o comportamento de $F(x)$ perto de $x=a$: para $x<a$ (átomos mais próximos que a distância de equilíbrio), tem-se $a/x>1$, e o termo em $(a/x)^{13}$ domina sobre o termo em $(a/x)^{7}$ (potência maior do mesmo número $>1$), de modo que $F(x)>0$ — a força é repulsiva, afastando os átomos. Para $x>a$, tem-se $a/x<1$, e agora o termo em $(a/x)^{7}$ domina (fração elevada a uma potência menor é maior), logo $F(x)<0$ — a força é atrativa, aproximando os átomos. Como a força aponta sempre de volta para $x=a$ em ambos os lados, o equilíbrio em $x=a$ é **estável**.

6. Avalio a energia potencial exatamente em $x=a$: como $a/x=1$,

$$U(a) = D\left[1^{12} - 2\cdot1^{6}\right] = D(1-2) = -D$$

7. Esse é o valor mínimo de $U(x)$ (o equilíbrio estável corresponde a um mínimo da energia potencial), e o nível zero de energia foi escolhido de forma que $U\to0$ quando $x\to\infty$ (átomos infinitamente afastados, sem interação). Partindo do fundo do poço ($x=a$, $U=-D$), é preciso fornecer à molécula uma energia mínima igual a $0-(-D)=D$ para que o movimento se torne ilimitado ($E>0$) e os átomos se afastem indefinidamente — ou seja, para dissociar a molécula. Por isso $D$ é chamado de **energia de dissociação** da molécula.

## Resultado

$$\boxed{F(x) = \frac{12D}{a}\left[\left(\frac{a}{x}\right)^{13} - \left(\frac{a}{x}\right)^{7}\right],\qquad x=a\ \text{(equilíbrio estável)},\qquad U(a) = -D\ \text{(energia de dissociação }D\text{)}}$$

![Resultado](resultado.png)

O gráfico mostra $U/D$ em função de $x/a$ (variáveis reduzidas adimensionais): o poço de potencial com mínimo exatamente em $x/a=1$, onde $U/D=-1$, flanqueado pelo ramo fortemente repulsivo para $x<a$ e pelo ramo atrativo, mais suave, para $x>a$.

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
