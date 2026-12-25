# **MOYSÉS · FÍSICA BÁSICA 1 · EXEMPLOS**

<p align="center">
<img src="https://img.shields.io/badge/Moys%C3%A9s%20Nussenzveig-4%C2%AA%20ed.-004080?style=for-the-badge" />
<img src="https://img.shields.io/badge/F%C3%ADsica%20B%C3%A1sica-Mec%C3%A2nica-0A66C2?style=for-the-badge" />
<img src="https://img.shields.io/badge/Python-Matplotlib-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/Licen%C3%A7a-MIT-green?style=for-the-badge" />
</p>

Soluções dos **exemplos resolvidos** que aparecem no meio do texto do **Curso de Física Básica 1 — Mecânica** (H. Moysés Nussenzveig, 4ª ed., Blucher), organizadas por capítulo. São distintos dos problemas de fim de capítulo, que estão no repositório **moyses-fisica-1**.

Os enunciados estão resumidos/reescritos; o texto original está no livro.

Autora: Manuela Yasmin Menezes Machado · [LinkedIn](https://www.linkedin.com/in/profmachado/)

## Estrutura

```
MOYSES-EX/
├── README.md                 ← Este sumário
├── LICENSE                   ← MIT
└── capitulo-NN/              ← Um capítulo por pasta
    ├── README.md             ← Índice do capítulo: tema, resposta e imagem de cada exemplo
    └── exemplo-NN/            ← Um exemplo por pasta
        ├── README.md         ← Enunciado, solução passo a passo e resultado
        ├── solucao.py        ← Código que faz as contas e gera a imagem (quando há)
        ├── resultado.png     ← Gráfico ou equação final
        └── SOLUÇÃO/          ← Dossiê da solução em LaTeX
            ├── solucao.tex
            └── solucao.pdf
```

## Como rodar

```bash
pip install matplotlib numpy
cd capitulo-01/exemplo-03
python solucao.py
```

## Sumário

### [CAPÍTULO 1 · INTRODUÇÃO](capitulo-01/)

| | | |
|:-:|:-:|:-:|
| <a href="capitulo-01/exemplo-01/"><img src="capitulo-01/exemplo-01/resultado.png" width="200"><br><b>1.1</b> Velocidade da luz em notação científica</a> | <a href="capitulo-01/exemplo-02/"><img src="capitulo-01/exemplo-02/resultado.png" width="200"><br><b>1.2</b> Segundos em 1 ano, ano-luz e células do corpo</a> | <a href="capitulo-01/exemplo-03/"><img src="capitulo-01/exemplo-03/resultado.png" width="200"><br><b>1.3</b> Datação radioativa pelo potássio-40</a> |

### [CAPÍTULO 2 · MOVIMENTO UNIDIMENSIONAL](capitulo-02/)

| | | | |
|:-:|:-:|:-:|:-:|
| <a href="capitulo-02/exemplo-01/"><img src="capitulo-02/exemplo-01/resultado.png" width="200"><br><b>2.1</b> Velocidade instantânea na queda livre</a> | <a href="capitulo-02/exemplo-02/"><img src="capitulo-02/exemplo-02/resultado.png" width="200"><br><b>2.2</b> Derivada de uma função quadrática genérica</a> | <a href="capitulo-02/exemplo-03/"><img src="capitulo-02/exemplo-03/resultado.png" width="200"><br><b>2.3</b> O problema inverso (integração pela área)</a> | <a href="capitulo-02/exemplo-04/"><img src="capitulo-02/exemplo-04/resultado.png" width="200"><br><b>2.4</b> Freada uniforme de um carro</a> |

### [CAPÍTULO 3 · MOVIMENTO BIDIMENSIONAL](capitulo-03/)

| | | | |
|:-:|:-:|:-:|:-:|
| <a href="capitulo-03/exemplo-01/"><img src="capitulo-03/exemplo-01/resultado.png" width="200"><br><b>3.1</b> Deslocamento relativo</a> | <a href="capitulo-03/exemplo-02/"><img src="capitulo-03/exemplo-02/resultado.png" width="200"><br><b>3.2</b> Queda livre do feixe atômico de césio</a> | <a href="capitulo-03/exemplo-03/"><img src="capitulo-03/exemplo-03/resultado.png" width="200"><br><b>3.3</b> Aceleração centrípeta da Lua</a> | <a href="capitulo-03/exemplo-04/"><img src="capitulo-03/exemplo-04/resultado.png" width="200"><br><b>3.4</b> Movimento circular uniformemente acelerado</a> |

### [CAPÍTULO 4 · OS PRINCÍPIOS DA DINÂMICA](capitulo-04/)

| | | |
|:-:|:-:|:-:|
| <a href="capitulo-04/exemplo-01/"><img src="capitulo-04/exemplo-01/resultado.png" width="200"><br><b>4.1</b> Força-peso</a> | <a href="capitulo-04/exemplo-02/"><img src="capitulo-04/exemplo-02/resultado.png" width="200"><br><b>4.2</b> Plano inclinado sem atrito</a> | <a href="capitulo-04/exemplo-03/"><img src="capitulo-04/exemplo-03/resultado.png" width="200"><br><b>4.3</b> Funda — força centrípeta</a> |
| <a href="capitulo-04/exemplo-04/"><img src="capitulo-04/exemplo-04/resultado.png" width="200"><br><b>4.4</b> Pressionando uma pedra com o dedo</a> | <a href="capitulo-04/exemplo-05/"><img src="capitulo-04/exemplo-05/resultado.png" width="200"><br><b>4.5</b> Reação à força-peso</a> | <a href="capitulo-04/exemplo-06/"><img src="capitulo-04/exemplo-06/resultado.png" width="200"><br><b>4.6</b> Reação da funda sobre a mão</a> |
| <a href="capitulo-04/exemplo-07/"><img src="capitulo-04/exemplo-07/resultado.png" width="200"><br><b>4.7</b> Partícula em equilíbrio sobre mesa</a> | <a href="capitulo-04/exemplo-08/"><img src="capitulo-04/exemplo-08/resultado.png" width="200"><br><b>4.8</b> Plano inclinado com atrito</a> | <a href="capitulo-04/exemplo-09/"><img src="capitulo-04/exemplo-09/resultado.png" width="200"><br><b>4.9</b> Cavalo puxando uma pedra — 3ª lei</a> |

### [CAPÍTULO 5 · APLICAÇÕES DAS LEIS DE NEWTON](capitulo-05/)

| | | |
|:-:|:-:|:-:|
| <a href="capitulo-05/exemplo-01/"><img src="capitulo-05/exemplo-01/resultado.png" width="200"><br><b>5.1</b> Bloco sobre plano com atrito, puxado em ângulo</a> | <a href="capitulo-05/exemplo-02/"><b>5.2</b> Par de blocos ligados por um fio</a> | <a href="capitulo-05/exemplo-03/"><img src="capitulo-05/exemplo-03/resultado.png" width="200"><br><b>5.3</b> Sistema de duas polias e dois fios</a> |
| <a href="capitulo-05/exemplo-04/"><img src="capitulo-05/exemplo-04/resultado.png" width="200"><br><b>5.4</b> Pêndulo cônico</a> | <a href="capitulo-05/exemplo-05/"><img src="capitulo-05/exemplo-05/resultado.png" width="200"><br><b>5.5</b> Superelevação de curvas</a> | |

### [CAPÍTULO 6 · TRABALHO E ENERGIA MECÂNICA](capitulo-06/)

| | | |
|:-:|:-:|:-:|
| <a href="capitulo-06/exemplo-01/"><img src="capitulo-06/exemplo-01/resultado.png" width="200"><br><b>6.1</b> Bola quicando elasticamente entre energia potencial e cinética</a> | <a href="capitulo-06/exemplo-02/"><b>6.2</b> Conservação da energia no pêndulo e na montanha-russa</a> | <a href="capitulo-06/exemplo-03/"><img src="capitulo-06/exemplo-03/resultado.png" width="200"><br><b>6.3</b> O potencial de Lennard-Jones</a> |

### [CAPÍTULO 7 · CONSERVAÇÃO DA ENERGIA NO MOVIMENTO GERAL](capitulo-07/)

Capítulo teórico (produto escalar, integral de linha, gradiente, campos e potência) — sem exemplos numerados no texto.

### [CAPÍTULO 8 · CONSERVAÇÃO DO MOMENTO](capitulo-08/)

| | |
|:-:|:-:|
| <a href="capitulo-08/exemplo-01/"><img src="capitulo-08/exemplo-01/resultado.png" width="200"><br><b>8.1</b> CM de placa triangular — intersecção das 3 medianas</a> | <a href="capitulo-08/exemplo-02/"><img src="capitulo-08/exemplo-02/resultado.png" width="200"><br><b>8.2</b> CM de placa trapezoidal — decomposição em dois triângulos</a> |

### [CAPÍTULO 9 · COLISÕES](capitulo-09/)

Capítulo com exemplos resolvidos apenas em prosa, sem numeração — sem exemplos numerados no texto.

### [CAPÍTULO 10 · GRAVITAÇÃO](capitulo-10/)

Capítulo histórico/dedutivo, sem exemplos numerados no texto.

### [CAPÍTULO 11 · MOMENTO ANGULAR](capitulo-11/)

| | |
|:-:|:-:|
| <a href="capitulo-11/exemplo-01/"><img src="capitulo-11/exemplo-01/resultado.png" width="200"><br><b>11.1</b> Disco girando preso a um fio puxado por um furo</a> | <a href="capitulo-11/exemplo-02/"><img src="capitulo-11/exemplo-02/resultado.png" width="200"><br><b>11.2</b> Torque de um binário de forças (haltere)</a> |

### [CAPÍTULO 12 · ESTÁTICA DE CORPOS RÍGIDOS](capitulo-12/)

| |
|:-:|
| <a href="capitulo-12/exemplo-01/"><img src="capitulo-12/exemplo-01/resultado.png" width="200"><br><b>12.1</b> Centro de gravidade por suspensão em dois pontos</a> |

### [CAPÍTULO 13 · REFERENCIAIS NÃO INERCIAIS](capitulo-13/)

| |
|:-:|
| <a href="capitulo-13/exemplo-01/"><img src="capitulo-13/exemplo-01/resultado.png" width="200"><br><b>13.1</b> Força inercial num foguete acelerado</a> |
