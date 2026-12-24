# **EXEMPLO 6.1 · BOLA QUICANDO ELASTICAMENTE ENTRE ENERGIA POTENCIAL E CINÉTICA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 6 (Trabalho e Energia Mecânica), Seção 6.2 (Trabalho e Energia), Exemplo 1, p.109.

## Enunciado

Uma bola de massa $m$ é abandonada em repouso de uma altura $z_0$ acima do chão. Ao atingir o solo, ela sofre uma colisão perfeitamente elástica cujo único efeito é inverter o sentido de sua velocidade, de $v$ para $-v$, sem perda de módulo. A bola volta então a subir até a mesma altura inicial $z_0$, e o processo se repete indefinidamente. Descreva como a energia cinética e a energia potencial gravitacional variam ao longo do tempo, e mostre que a energia mecânica total se conserva.

## Solução

1. Enquanto a bola está em queda livre ou subindo livremente (sem contato com o chão), a única força que age sobre ela é o peso $-mg$, que é conservativa. Escolho o eixo $Oz$ vertical, com origem no chão e sentido positivo para cima, de modo que a energia potencial gravitacional seja $U(z) = mgz$.

2. A energia cinética da bola, de massa $m$ e velocidade instantânea $v$, é

$$T = \frac{1}{2}mv^2$$

3. No instante da colisão elástica com o chão, a velocidade apenas troca de sinal ($v \to -v$), de modo que $v^2$ — e portanto $T$ — não muda nesse instante. A colisão não realiza trabalho líquido sobre a bola ao longo de um ciclo completo: ela apenas redireciona o movimento, preservando o módulo da velocidade.

4. Como a força peso é a única força que realiza trabalho durante os trechos de voo livre, e ela é conservativa, a energia mecânica total

$$E = T + U = \frac{1}{2}mv^2 + mgz$$

permanece constante ao longo de toda a trajetória, inclusive atravessando o instante da colisão (pelo item 3).

5. Para obter o movimento explícito, tomo o instante $t=0$ como o da soltura, em $z=z_0$ e $v=0$. Durante a descida, a bola está em queda livre a partir do repouso, logo

$$z(t) = z_0 - \frac{1}{2}gt^2,\qquad v(t) = -gt,\qquad 0 \le t \le t_1$$

onde $t_1=\sqrt{2z_0/g}$ é o tempo que a bola leva para atingir o chão ($z=0$).

6. No instante $t_1$ ocorre a colisão elástica, que inverte a velocidade de $-gt_1$ para $+gt_1$. Por simetria temporal em torno de $t_1$, o trecho de subida que se segue é o espelho do trecho de descida: a bola sobe repetindo, na ordem inversa, as mesmas alturas e módulos de velocidade, atingindo novamente $z=z_0$ com $v=0$ no instante $2t_1$. O ciclo completo (descida + subida) tem duração $T_{\text{ciclo}}=2t_1$, e se repete indefinidamente.

7. Avaliando a energia nos dois pontos extremos do movimento: em $z=z_0$ (ponto mais alto, $v=0$) a energia é puramente potencial,

$$E = U(z_0) = mgz_0$$

e no chão ($z=0$, com $|v|=gt_1=\sqrt{2gz_0}$) a energia é puramente cinética,

$$E = T = \frac{1}{2}m\left(\sqrt{2gz_0}\right)^2 = mgz_0$$

Os dois valores coincidem, confirmando a conservação de $E=mgz_0$ em todo instante — o que está de acordo com o item 4.

## Resultado

$$\boxed{E = T + U = mgz_0 = \text{constante}, \quad \text{alternando entre } U_{\max}=mgz_0\ (\text{no topo}) \text{ e } T_{\max}=mgz_0\ (\text{no chão})}$$

![Resultado](resultado.png)

O gráfico usa $m=0{,}2\ \text{kg}$ e $z_0=5\ \text{m}$ (valores escolhidos para ilustrar o fenômeno). $T(t)$ e $U(t)$ oscilam em oposição de fase — cada uma vale zero exatamente quando a outra é máxima — enquanto a soma $E=T+U=mgz_0=9{,}8\ \text{J}$ permanece constante, mesmo atravessando os instantes de colisão com o chão.

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
