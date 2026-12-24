# **EXEMPLO 2.4 · FREADA UNIFORME DE UM CARRO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 2 (Movimento retilíneo uniformemente acelerado), exemplo do texto.

## Enunciado

Um motorista aciona o freio do carro de forma uniforme (aceleração constante), fazendo a velocidade cair de 60 km/h para 30 km/h em 5 s. Mantendo essa mesma frenagem uniforme até o carro parar completamente, pergunta-se: que distância adicional o carro ainda percorre depois de atingir 30 km/h, e quanto tempo a mais ele leva até parar?

## Solução

1. Converto as velocidades para o SI ($1$ km/h $=1000/3600$ m/s):

$$v_0 = 60\ \text{km/h} = 16,67\ \text{m/s}, \qquad v_1 = 30\ \text{km/h} = 8,33\ \text{m/s}$$

2. Como a frenagem é uniforme, a aceleração instantânea coincide com a aceleração média no intervalo de $t_0=0$ a $t_1=5$ s:

$$a = \frac{v_1-v_0}{t_1-t_0} = \frac{8,33-16,67}{5} \approx -1,67\ \text{m/s}^2$$

O sinal negativo indica que a aceleração se opõe ao sentido do movimento — é a frenagem.

3. Para a distância adicional percorrida entre o instante em que o carro está a $30$ km/h e o instante em que para ($v=0$), uso a relação entre velocidade e posição que dispensa o tempo,

$$v^2 = v_1^2+2a(x-x_1)$$

e isolo o deslocamento, com $v=0$ e $v_1=8,33$ m/s:

$$x-x_1 = \frac{0-v_1^2}{2a} = \frac{-(8,33)^2}{2\times(-1,67)} \approx 20,83\ \text{m}$$

4. Para o tempo adicional até parar, uso $v=v_1+a(t-t_1)$, novamente com $v=0$:

$$t-t_1 = \frac{0-v_1}{a} = \frac{-8,33}{-1,67} \approx 5\ \text{s}$$

5. É uma coincidência numérica (decorrente dos valores escolhidos) que esse tempo adicional seja igual aos 5 s do enunciado — não é um resultado geral, mas sim consequência de $v_1$ ser exatamente a metade de $v_0$ nesta frenagem uniforme.

## Resultado

$$a \approx -1,67\ \text{m/s}^2, \qquad \Delta x \approx 20,83\ \text{m}, \qquad \Delta t \approx 5\ \text{s}$$

![Resultado](resultado.png)

O painel da esquerda mostra a velocidade $v(t)$ caindo linearmente de $60$ km/h a $0$, com os três instantes marcados (início da frenagem, $30$ km/h aos $5$ s, e parada aos $10$ s); o painel da direita mostra a posição $x(t)$ correspondente, uma parábola côncava para baixo, com os mesmos três instantes destacados.

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
