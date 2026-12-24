# **EXEMPLO 2.1 · VELOCIDADE INSTANTÂNEA NA QUEDA LIVRE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 2 (Velocidade instantânea), exemplo do texto.

## Enunciado

Numa experiência de queda livre de uma bolinha, o gráfico posição×tempo tem o formato de uma parábola, com $x$ em metros e $t$ em segundos:

$$x(t) = 5t^2$$

Qual é a velocidade instantânea da bolinha no instante $t=1$ s? Para responder sem ainda dispor do conceito de derivada, a ideia é calcular velocidades médias em intervalos cada vez menores, centrados em $t=1$ s — "antes" e "depois" desse instante — e observar para que valor elas convergem.

## Solução

1. A velocidade média entre dois instantes $t_1$ e $t_2$ é

$$\bar v_{t_1\to t_2} = \frac{x(t_2)-x(t_1)}{t_2-t_1}$$

2. Tomo primeiro intervalos de $\Delta t = 1$ s, um antes e um depois de $t=1$ s:

$$\bar v_{0\to1} = \frac{x(1)-x(0)}{1-0} = \frac{5-0}{1} = 5\ \text{m/s}, \qquad \bar v_{1\to2} = \frac{x(2)-x(1)}{2-1} = \frac{20-5}{1} = 15\ \text{m/s}$$

3. Repito com $\Delta t = 0,1$ s:

$$\bar v_{0,9\to1} = \frac{x(1)-x(0,9)}{0,1} = \frac{5,00-4,05}{0,1} = 9,5\ \text{m/s}, \qquad \bar v_{1\to1,1} = \frac{x(1,1)-x(1)}{0,1} = \frac{6,05-5,00}{0,1} = 10,5\ \text{m/s}$$

4. E com $\Delta t = 0,01$ s:

$$\bar v_{0,99\to1} = \frac{5,0000-4,9005}{0,01} = 9,95\ \text{m/s}, \qquad \bar v_{1\to1,01} = \frac{5,1005-5,0000}{0,01} = 10,05\ \text{m/s}$$

5. Como a parábola é côncava para cima, cada par de velocidades médias cerca o valor procurado por falta e por excesso: $5<v<15$, depois $9,5<v<10,5$, depois $9,95<v<10,05$. A sequência converge claramente para

$$v(1) = 10\ \text{m/s}$$

6. Esse limite pode ser obtido diretamente, sem tabelar valores numéricos, calculando a razão incremental para um $\Delta t$ genérico em torno de $t_0=1$ s:

$$\Delta x = x(1+\Delta t) - x(1) = 5(1+\Delta t)^2 - 5 = 10\,\Delta t + 5(\Delta t)^2$$

$$\bar v_{1\to1+\Delta t} = \frac{\Delta x}{\Delta t} = 10 + 5\,\Delta t$$

7. Fazendo $\Delta t\to0$, o termo $5\,\Delta t$ desaparece e sobra exatamente o valor sugerido pela tabela:

$$v(1) = \lim_{\Delta t\to0}(10+5\,\Delta t) = 10\ \text{m/s}$$

8. Esse procedimento — a razão $\Delta x/\Delta t$ tomada no limite $\Delta t\to0$ — é, por definição, a derivada de $x(t)$ em $t_0$, e representa geometricamente a inclinação da reta tangente ao gráfico $x\times t$ nesse ponto (as retas secantes dos passos 2 a 4 vão se alinhando com essa tangente à medida que $\Delta t$ diminui).

## Resultado

$$v(1\,\text{s}) = 10\ \text{m/s}$$

![Resultado](resultado.png)

O gráfico mostra a parábola $x(t)=5t^2$ e as três secantes usadas (cinza para $\Delta t=1$ s, laranja para $0,1$ s, vermelho para $0,01$ s): à medida que $\Delta t$ diminui, a secante gira em torno do ponto $t=1$ s e se aproxima da reta tangente, cuja inclinação é a velocidade instantânea de $10$ m/s.

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
