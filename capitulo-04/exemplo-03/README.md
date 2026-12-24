# **EXEMPLO 4.3 · A FUNDA (FORÇA CENTRÍPETA)**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 4 (Os princípios da dinâmica), Seção 4.4 (Discussão da 2ª lei), Exemplo 3, p.73.

## Enunciado

Retome o movimento circular uniforme já estudado no capítulo anterior: uma partícula de massa $m$ percorre, com velocidade escalar constante $v$, uma trajetória circular de raio $r$. Sabendo que esse é um movimento acelerado (a direção da velocidade muda continuamente), encontre a força resultante necessária para mantê-lo, em termos de $m$, $v$, $r$ e do versor radial $\hat{\mathbf{r}}$. Em seguida, descreva fisicamente o papel do fio de uma funda nessa força, e o que ocorre se o fio for solto.

## Solução

1. Pela 2ª lei de Newton, $\mathbf{F}=m\mathbf{a}$, a força resultante sobre a partícula é proporcional à sua aceleração. No movimento circular uniforme, a aceleração é puramente centrípeta — isto é, dirigida para o centro do círculo, com magnitude $v^2/r$ (resultado já obtido na cinemática do movimento circular).

2. Escrevendo a aceleração centrípeta na forma vetorial, com $\hat{\mathbf{r}}$ o versor radial apontando do centro para a partícula,

$$\mathbf{a}=-\frac{v^2}{r}\hat{\mathbf{r}}$$

(o sinal negativo porque a aceleração aponta para o centro, isto é, no sentido oposto a $\hat{\mathbf{r}}$).

3. Substituindo na 2ª lei, a força resultante necessária para manter o movimento circular uniforme — a *força centrípeta* — é

$$\mathbf{F}=-\frac{mv^2}{r}\hat{\mathbf{r}}$$

4. No caso concreto de uma funda (uma pedra amarrada à ponta de um fio, girada pela mão), é exatamente essa força centrípeta que o fio exerce sobre a pedra, transmitindo o puxão exercido pela mão. Sem essa tração permanente dirigida ao centro, a pedra não poderia curvar sua trajetória.

5. Se em algum ponto $P$ da órbita o fio for solto, a força centrípeta cai subitamente a zero (desprezando a força-peso); pela lei da inércia (1ª lei), a partícula passa então a se mover em linha reta, com velocidade constante igual à velocidade que tinha em $P$ — tangente ao círculo naquele ponto. É o conhecido efeito de a pedra "sair pela tangente" quando se solta a funda.

## Resultado

$$\boxed{\mathbf{F}=-\dfrac{mv^2}{r}\hat{\mathbf{r}}}$$

![Resultado](resultado.png)

## Observação

Este exemplo é uma dedução vetorial geral, sem valores numéricos específicos. A imagem acima é apenas uma miniatura esquemática (força centrípeta $\mathbf{F}$ e velocidade tangencial $\mathbf{v}$); não há `solucao.py` nesta pasta.

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
