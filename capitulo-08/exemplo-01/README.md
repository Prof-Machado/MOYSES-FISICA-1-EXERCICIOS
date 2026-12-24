# **EXEMPLO 8.1 · CM DE PLACA TRIANGULAR**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8 (Conservação do Momento), Seção 8.4 (Determinação do centro de massa), Exemplo 1, p.158-159.

## Enunciado

Considere uma placa triangular homogênea, de vértices $A$, $B$ e $C$. Mostre que o CM dessa placa fica sobre a mediana $CM_1$ relativa ao lado $AB$ (o segmento que liga o vértice $C$ ao ponto médio de $AB$), e, por simetria, também sobre as outras duas medianas — logo o CM é o ponto de encontro das três medianas, a uma distância de $2/3$ de cada vértice até o ponto médio do lado oposto.

## Solução

1. Uma placa homogênea que possui um eixo de simetria tem seu CM sobre esse eixo: para cada elemento de massa de um lado do eixo existe um elemento igual, simetricamente colocado do outro lado, e esses pares se cancelam na integral $\int \mathbf{r}'\,dm=0$ relativa a qualquer ponto do eixo.

2. Mostro que a mediana $CM_1$ (ligando o vértice $C$ ao ponto médio $M_1$ do lado $AB$) é um eixo de simetria da *distribuição de massa* do triângulo — mesmo não sendo um eixo de simetria da figura geométrica. Para isso, subdivido mentalmente o triângulo em um número muito grande de faixas finas, todas paralelas à base $AB$. Cada faixa é um retângulo estreito cujo centro fica exatamente sobre $CM_1$, pois os triângulos $ACM_1$ e $BCM_1$ têm a mesma área (ambos com base igual a metade de $AB$ e mesma altura) — logo cada faixa é dividida ao meio, em massa, pela mediana $CM_1$.

3. Como isso vale para todas as faixas, a distribuição inteira de massa é simétrica em relação a $CM_1$, e pelo item 1 o CM do triângulo está sobre $CM_1$.

4. O mesmo argumento, repetido com faixas paralelas a $AC$ e a $BC$, mostra que o CM também está sobre as medianas $AM_3$ (relativa a $BC$) e $BM_2$ (relativa a $AC$).

5. Como o CM é um único ponto, ele tem que ser a intersecção comum das três medianas — o **baricentro** (ou centroide) do triângulo. Geometricamente, esse ponto fica a $2/3$ da distância de cada vértice até o ponto médio do lado oposto.

6. Para expressar o CM em coordenadas, parto de vértices $A=(x_A,y_A)$, $B=(x_B,y_B)$, $C=(x_C,y_C)$. O ponto a $2/3$ do caminho do vértice $C$ até $M_1=\frac{A+B}{2}$ é

$$\mathbf{R} = C + \frac{2}{3}\left(\frac{A+B}{2}-C\right) = C + \frac{A+B-2C}{3} = \frac{A+B+C}{3}$$

ou seja, o CM de uma placa triangular homogênea é simplesmente a **média aritmética dos três vértices**. Essa expressão é simétrica em $A$, $B$, $C$, de modo que o mesmo resultado se obtém partindo de qualquer uma das três medianas — confirmando que as três se cruzam nesse ponto.

## Resultado

$$\boxed{\mathbf{R}_{CM} = \frac{A+B+C}{3}}$$

O código verifica numericamente, para um triângulo concreto ($A=(0,0)$, $B=(6,0)$, $C=(3,5)$), que o ponto a $2/3$ de cada uma das três medianas (partindo do vértice) coincide com $(A+B+C)/3$, e plota o triângulo com as três medianas e o CM marcado, reproduzindo a Fig. 8.9 do livro.

![Resultado](resultado.png)

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
