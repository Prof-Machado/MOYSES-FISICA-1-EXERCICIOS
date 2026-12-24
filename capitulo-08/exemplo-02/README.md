# **EXEMPLO 8.2 · CM DE PLACA TRAPEZOIDAL**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8 (Conservação do Momento), Seção 8.4 (Determinação do centro de massa), Exemplo 2, p.159.

## Enunciado

Considere uma placa trapezoidal homogênea $ABCD$, com $AB$ a base maior e $DC$ a base menor (lados paralelos). Mostre que o CM dessa placa está sobre o segmento $M_1M_2$ que une os pontos médios das duas bases e, decompondo o trapézio em dois triângulos pela diagonal $BD$, localize o CM como a intersecção de $M_1M_2$ com o segmento que une os CMs desses dois triângulos.

## Solução

1. O segmento $M_1M_2$, unindo o ponto médio $M_1$ de $AB$ ao ponto médio $M_2$ de $DC$, é um eixo de simetria da distribuição de massa do trapézio: subdividindo a placa em faixas finas paralelas às bases, cada faixa é um segmento de reta cujo ponto médio está exatamente sobre $M_1M_2$ (pois as bases $AB$ e $DC$ são paralelas e $M_1$, $M_2$ são seus pontos médios, logo toda faixa intermediária também é bissectada nesse mesmo eixo). Pelo mesmo argumento de simetria do Exemplo 8.1, o CM do trapézio tem que estar sobre $M_1M_2$.

2. Para localizar exatamente onde sobre $M_1M_2$, decomponho o trapézio em dois triângulos através da diagonal $BD$: o triângulo $ABD$ (de massa $m_1$, proporcional à sua área $S_1$) e o triângulo $BCD$ (de massa $m_2 \propto S_2$).

3. Pelo Exemplo 8.1, o CM de cada triângulo é a média dos seus vértices:
$$C_1 = \frac{A+B+D}{3} \qquad\qquad C_2 = \frac{B+C+D}{3}$$

4. Tratando cada triângulo como uma partícula pontual de massa $m_1$ em $C_1$ e massa $m_2$ em $C_2$ — o que é válido porque o CM de um sistema de partes não depende de como a massa está distribuída dentro de cada parte, apenas da massa total e do CM de cada parte (Eq. 8.4.1) —, o CM do conjunto cai sobre o segmento $C_1C_2$, na posição de média ponderada pelas massas (ou, equivalentemente, pelas áreas, já que a placa é homogênea e de espessura constante):

$$\mathbf{R}_{CM} = \frac{S_1\,C_1 + S_2\,C_2}{S_1+S_2}$$

5. Como esse mesmo ponto também precisa estar sobre o eixo de simetria $M_1M_2$ (item 1), o CM do trapézio é exatamente a **intersecção do segmento $C_1C_2$ com o segmento $M_1M_2$**.

## Resultado

$$\boxed{\mathbf{R}_{CM} = \frac{S_1\,C_1 + S_2\,C_2}{S_1+S_2} = M_1M_2 \cap C_1C_2}$$

O código escolhe um trapézio concreto ($A=(0,0)$, $B=(6,0)$, $C=(4,4)$, $D=(1,4)$), calcula $C_1$, $C_2$, $M_1$, $M_2$, obtém o CM pela média ponderada pelas áreas dos dois triângulos e verifica numericamente que esse ponto é colinear com $M_1$ e $M_2$ (área do "triângulo" $M_1 M_2 \mathrm{CM} \approx 0$), confirmando que o CM cai de fato na intersecção $M_1M_2 \cap C_1C_2$ — reproduzindo a Fig. 8.10 do livro.

![Resultado](resultado.png)

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
