# **EXEMPLO 3.2 · QUEDA LIVRE DE UM FEIXE ATÔMICO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3 (Movimento de projéteis), exemplo do texto.

## Enunciado

Numa experiência histórica de 1947 (Estermann, Simpson e Stern), átomos de césio evaporados de um forno a 450 K formam um feixe colimado que viaja horizontalmente, dentro de um tubo em alto vácuo, com velocidade média de aproximadamente 300 m/s. O feixe percorre uma distância horizontal de cerca de 2 m até atingir o detector. Trate o voo do feixe como o de um projétil disparado horizontalmente: calcule o tempo de percurso e de quanto os átomos caem, sob a ação da gravidade, nesse trajeto.

## Solução

1. O movimento se decompõe em duas componentes independentes, como em qualquer lançamento horizontal: horizontal, com velocidade constante $v$; e vertical, em queda livre a partir do repouso vertical, com aceleração $g$.

2. O tempo de percurso é o tempo para cobrir a distância horizontal $L$ com velocidade constante $v$:

$$t = \frac{L}{v} = \frac{2\ \text{m}}{300\ \text{m/s}} = \frac{1}{150}\ \text{s} \approx 6,67\times10^{-3}\ \text{s}$$

3. Nesse mesmo intervalo, a componente vertical cai livremente a partir do repouso (o feixe sai do forno essencialmente horizontal), de modo que a queda é dada pela lei horária da queda livre,

$$h = \frac{1}{2}g t^2$$

4. Substituindo $g\approx9,8\ \text{m/s}^2$ e $t=1/150\ \text{s}$:

$$h = \frac{1}{2}\times9,8\times\left(\frac{1}{150}\right)^2\ \text{m} \approx 2,2\times10^{-4}\ \text{m}$$

5. Ou seja, a queda é de apenas cerca de $0,2$ mm — um deslocamento minúsculo, mas detectável experimentalmente porque o diâmetro do feixe e do fio do detector são ainda menores (cerca de dez vezes menores que essa queda). É justamente o alto vácuo do tubo que permite tratar o movimento dos átomos como um lançamento horizontal ideal, sem resistência do ar.

## Resultado

$$t \approx 6,67\times10^{-3}\ \text{s}, \qquad h \approx 2,2\times10^{-4}\ \text{m} \ (\approx 0,2\ \text{mm})$$

![Resultado](resultado.png)

O gráfico mostra a trajetória do feixe: no eixo horizontal, a distância percorrida (até 2 m); no eixo vertical, a queda em milímetros (fora de escala em relação ao eixo horizontal, para tornar visível a curvatura da parábola, que na realidade é extremamente achatada).

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
