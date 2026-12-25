# **EXEMPLO 12.1 · DETERMINAÇÃO DO CENTRO DE GRAVIDADE POR SUSPENSÃO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12 (Estática de Corpos Rígidos), exemplo do texto.

## Enunciado

Em um corpo qualquer, o peso de cada partícula contribui para o torque gravitacional total em torno de um ponto arbitrário; mostra-se que essa soma é idêntica à que se obteria se o peso inteiro do corpo estivesse concentrado em seu centro de massa. Pede-se descrever um procedimento experimental simples, baseado nessa propriedade, para localizar fisicamente esse ponto — chamado, nesse contexto, de **centro de gravidade** — num objeto de forma irregular, usando apenas um fio de prumo e dois pontos de suspensão.

## Solução

1. Para qualquer sistema de partículas sob a ação da gravidade, o torque resultante dos pesos individuais, tomado a partir de um ponto qualquer, é igual ao torque que o peso total $P$ produziria se estivesse aplicado sozinho no centro de massa. Isso decorre diretamente de $\sum_i \mathbf r_i\times m_i\mathbf g = \Big(\sum_i m_i\mathbf r_i\Big)\times\mathbf g = (M\mathbf R_{CM})\times\mathbf g$, já que $\mathbf g$ é o mesmo para todas as partículas. Assim, o sistema de forças-peso distribuídas é estaticamente equivalente a uma única força $P$ aplicada no CM, que por isso também recebe o nome de centro de gravidade $G$.

2. Suponho o corpo pendurado livremente por um único ponto $S_1$, por meio de um fio. No equilíbrio, duas forças atuam sobre o corpo: a tração do fio em $S_1$ e o peso $P$ aplicado em $G$. Para que a resultante das forças seja nula, a tração tem que valer $-P$; para que o torque resultante também seja nulo, essas duas forças de mesmo módulo e direções opostas precisam ter a **mesma linha de ação** — senão formariam um binário com torque não nulo (ver Exemplo 11.2).

3. Como a tração do fio atua ao longo do próprio fio, a linha de ação de $P$ (isto é, a reta vertical que passa por $G$) coincide com o prolongamento do fio de suspensão, a partir do ponto de apoio $S_1$. Ou seja: $G$ tem que estar sobre a vertical que passa por $S_1$.

4. Esse argumento, sozinho, só localiza uma reta — não um ponto. Repito então o procedimento suspendendo o mesmo corpo por um segundo ponto $S_2$, distinto do primeiro. Pelo mesmo raciocínio, $G$ também tem que estar sobre a vertical que passa por $S_2$.

5. Como $G$ é um único ponto do corpo, ele tem que satisfazer as duas condições ao mesmo tempo: $G$ é a intersecção das duas verticais traçadas a partir de $S_1$ e de $S_2$ (marcadas fisicamente, por exemplo, riscando a direção indicada por um fio de prumo preso em cada ponto de suspensão).

## Resultado

$$\boxed{G = (\text{vertical por } S_1)\ \cap\ (\text{vertical por } S_2)}$$

![Resultado](resultado.png)

O diagrama ilustra um objeto de contorno irregular suspenso sucessivamente pelos pontos $S_1$ e $S_2$: as duas verticais (linhas de prumo) tracejadas a partir de cada ponto de suspensão se cruzam exatamente no centro de gravidade $G$, que o código também calcula diretamente como a média das posições que definem o contorno, para comparação.

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
