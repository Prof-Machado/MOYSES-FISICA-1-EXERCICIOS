# **EXEMPLO 3.1 · DESLOCAMENTO RELATIVO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3 (Vetor posição e deslocamento), exemplo do texto.

## Enunciado

Sejam $\mathbf{r}_1=\overrightarrow{OP_1}$ e $\mathbf{r}_2=\overrightarrow{OP_2}$ os vetores posição de dois pontos $P_1$ e $P_2$, medidos a partir de uma origem comum $O$. Define-se o deslocamento relativo de $P_2$ em relação a $P_1$ como o vetor $\mathbf{r}_{12}=\overrightarrow{P_1P_2}$. Encontre uma expressão para $\mathbf{r}_{12}$ em termos de $\mathbf{r}_1$ e $\mathbf{r}_2$, e obtenha o módulo de $\mathbf{r}_{12}$ e o ângulo que ele faz com $\mathbf{r}_1$ a partir do módulo e da direção de $\mathbf{r}_1$ e $\mathbf{r}_2$.

## Solução

1. Pela regra do triângulo para soma (e subtração) de vetores, o caminho de $P_1$ a $P_2$ pode ser percorrido indo primeiro de $P_1$ a $O$ (isto é, $-\mathbf{r}_1$) e depois de $O$ a $P_2$ (isto é, $\mathbf{r}_2$):

$$\mathbf{r}_{12} = \mathbf{r}_2 - \mathbf{r}_1$$

2. Para o módulo, chamo $\theta$ o ângulo entre $\mathbf{r}_1$ e $\mathbf{r}_2$ e aplico a lei dos cossenos ao triângulo $OP_1P_2$, cujos dois lados que partem de $O$ têm comprimentos $r_1=|\mathbf{r}_1|$ e $r_2=|\mathbf{r}_2|$ e formam entre si o ângulo $\theta$:

$$|\mathbf{r}_{12}|^2 = r_1^2 + r_2^2 - 2r_1r_2\cos\theta$$

3. Essa mesma expressão pode ser conferida em coordenadas cartesianas: escrevendo $\mathbf{r}_i=(x_i,y_i)=(r_i\cos\theta_i,\, r_i\sin\theta_i)$ para $i=1,2$,

$$|\mathbf{r}_{12}|^2 = (x_2-x_1)^2+(y_2-y_1)^2 = r_1^2+r_2^2-2r_1r_2\big(\cos\theta_1\cos\theta_2+\sin\theta_1\sin\theta_2\big)$$

e, como $\cos\theta_1\cos\theta_2+\sin\theta_1\sin\theta_2=\cos(\theta_2-\theta_1)=\cos\theta$ (pois $\theta=\theta_2-\theta_1$ é o ângulo entre as duas direções), recupera-se exatamente a expressão do passo 2.

4. Para a direção de $\mathbf{r}_{12}$, chamo $\beta$ o ângulo entre $\mathbf{r}_{12}$ e $\mathbf{r}_1$ e aplico a lei dos senos ao mesmo triângulo: o lado $|\mathbf{r}_{12}|$ é oposto ao ângulo $\theta$ (ângulo em $O$), e o lado $r_2$ é oposto ao ângulo $\pi-\beta$ (ângulo externo em $P_1$, suplementar de $\beta$), de modo que

$$\frac{|\mathbf{r}_{12}|}{\sin\theta} = \frac{r_2}{\sin(\pi-\beta)} = \frac{r_2}{\sin\beta}$$

já que $\sin(\pi-\beta)=\sin\beta$. Isolando:

$$\sin\beta = \frac{r_2\sin\theta}{|\mathbf{r}_{12}|}$$

5. Se, em vez do ângulo com $\mathbf{r}_1$, quiser o ângulo $\theta_{12}$ que $\mathbf{r}_{12}$ faz com o eixo $Ox$ do sistema de coordenadas, basta usar as componentes de $\mathbf{r}_{12}=(x_2-x_1,\,y_2-y_1)$:

$$\cos\theta_{12} = \frac{x_2-x_1}{|\mathbf{r}_{12}|} = \frac{r_2\cos\theta_2-r_1\cos\theta_1}{|\mathbf{r}_{12}|}, \qquad \sin\theta_{12} = \frac{y_2-y_1}{|\mathbf{r}_{12}|} = \frac{r_2\sin\theta_2-r_1\sin\theta_1}{|\mathbf{r}_{12}|}$$

## Resultado

$$\mathbf{r}_{12}=\mathbf{r}_2-\mathbf{r}_1, \qquad |\mathbf{r}_{12}|^2 = r_1^2+r_2^2-2r_1r_2\cos\theta, \qquad \sin\beta = \frac{r_2\sin\theta}{|\mathbf{r}_{12}|}$$

![Resultado](resultado.png)

A imagem (com valores arbitrários de $r_1$, $r_2$ e dos ângulos, só para ilustrar) mostra a construção gráfica do vetor $\mathbf{r}_{12}=\mathbf{r}_2-\mathbf{r}_1$ a partir dos vetores posição $\mathbf{r}_1$ e $\mathbf{r}_2$.

## Observação

Trata-se de uma dedução simbólica (sem números específicos do livro); por isso não há `solucao.py` nesta pasta — a imagem acima é apenas ilustrativa.

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
