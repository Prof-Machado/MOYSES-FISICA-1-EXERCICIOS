# **EXEMPLO 1.2 · TRÊS ESTIMATIVAS DE ORDEM DE GRANDEZA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 1 (Ordens de grandeza), exemplos do texto.

## Enunciado

Antes de qualquer cálculo detalhado, um físico precisa saber estimar rapidamente a ordem de grandeza de um número. Três estimativas ilustram essa habilidade: (a) quantos segundos existem em um ano; (b) qual é, em metros, a distância que a luz percorre em um ano (o ano-luz); (c) quantas células tem, aproximadamente, o corpo humano.

## Solução

### (a) Segundos em um ano

1. Um ano tem cerca de 12 meses de 30 dias, ou seja

$$1\ \text{ano} \sim 12\times30 = 3,6\times10^{2}\ \text{dias}$$

2. Um dia tem

$$1\ \text{dia} = 24\times60\times60 \sim 8,6\times10^{4}\ \text{s}$$

3. Multiplicando as duas estimativas:

$$1\ \text{ano} \sim 8,6\times10^{4}\times3,6\times10^{2}\ \text{s} \approx 3\times10^{7}\ \text{s}$$

### (b) O ano-luz

1. O ano-luz é, por definição, a distância percorrida pela luz no vácuo durante um ano. Usando $c\approx3\times10^{5}\ \text{km/s}$ e o resultado do item (a):

$$1\ \text{ano-luz} \sim 3\times10^{5}\ \text{km/s}\times3\times10^{7}\ \text{s} \approx 9\times10^{12}\ \text{km} \approx 9\times10^{15}\ \text{m}$$

### (c) Número de células do corpo humano

1. O menor objeto visível num bom microscópio ótico mede cerca de $1\ \mu\text{m}=10^{-6}\ \text{m}$ — a ordem de grandeza típica de uma célula é um pouco maior, digamos $10\ \mu\text{m}=10^{-5}\ \text{m}$ de diâmetro.

2. O volume de uma célula é então da ordem de

$$V_{\text{c\'elula}} \sim (10^{-5}\ \text{m})^3 = 10^{-15}\ \text{m}^3$$

3. O volume do corpo humano pode ser estimado grosseiramente como um cilindro de diâmetro $\sim 40\ \text{cm}$ e altura $\sim1,70\ \text{m}$:

$$V_{\text{corpo}} \sim \pi(0,2)^2\times1,70 \sim 10^{-1}\ \text{m}^3$$

4. O número de células é a razão entre os dois volumes:

$$N_{\text{c\'elulas}} \sim \frac{10^{-1}}{10^{-15}} = 10^{14}$$

5. Como os fatores numéricos usados (10 µm, cilindro de altura e diâmetro arredondados) não têm precisão alguma, o resultado pode errar por um fator de 10 ou 100 — mas a potência de 10 é o que importa numa estimativa como esta.

## Resultado

$$1\ \text{ano}\approx3\times10^{7}\ \text{s},\qquad 1\ \text{ano-luz}\approx9\times10^{15}\ \text{m},\qquad N_{\text{c\'elulas}}\sim10^{14}$$

![Resultado](resultado.png)

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
