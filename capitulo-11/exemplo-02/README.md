# **EXEMPLO 11.2 · TORQUE DE UM BINÁRIO DE FORÇAS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11 (Momento Angular), exemplo do texto.

## Enunciado

Dois corpos, ambos de massa $m$, são presos nas pontas de uma haste rígida e leve (de massa que se pode desprezar), com extensão total $l$, formando um haltere. Sobre cada corpo atua uma força externa própria, $\mathbf F_1$ e $\mathbf F_2$. Quer-se descrever o movimento do conjunto em termos da força resultante e do torque resultante calculados em relação ao centro de massa (o ponto médio $O$ da barra), e, a partir disso, mostrar que, quando a soma $\mathbf F_1+\mathbf F_2$ se anula — caso de um **binário** de forças iguais e opostas aplicadas em pontos diferentes —, o torque resultante passa a ser o mesmo não importa em relação a que ponto seja calculado.

## Solução

1. Chamo de $\mathbf F^{(ext)}=\mathbf F_1+\mathbf F_2$ a resultante das duas forças externas e de $\boldsymbol\tau'^{(ext)}$ o torque resultante calculado em relação ao centro de massa $O$ (ponto médio da barra). Pelas equações gerais de um sistema de partículas, o ponto $O$ se move como se toda a massa $2m$ estivesse ali concentrada sob a ação de $\mathbf F^{(ext)}$, enquanto a rotação em torno de $O$ obedece a $\boldsymbol\tau'^{(ext)} = I\,\boldsymbol\alpha$, com $I$ o momento de inércia do haltere em relação a $O$.

2. Quando $\mathbf F^{(ext)}$ e $\boldsymbol\tau'^{(ext)}$ são constantes no tempo, essas duas equações descrevem, simultaneamente: (i) o centro de massa executando um movimento retilíneo uniformemente acelerado, e (ii) o haltere girando em torno de $O$ com aceleração angular constante — um movimento circular uniformemente acelerado sobreposto à translação de $O$.

3. Verifico agora como o torque muda se, em vez de calculá-lo em relação a $O$, eu escolher outro ponto $O'$, deslocado de $O$ por um vetor fixo $\mathbf b$ (ou seja, $O' = O+\mathbf b$). Se $\mathbf r_1,\mathbf r_2$ são as posições das duas massas medidas a partir de $O$, então, a partir de $O'$, elas passam a ser $\mathbf r_1-\mathbf b,\ \mathbf r_2-\mathbf b$. O torque em relação a $O'$ fica

$$\boldsymbol\tau_{O'} = (\mathbf r_1-\mathbf b)\times\mathbf F_1 + (\mathbf r_2-\mathbf b)\times\mathbf F_2 = \underbrace{(\mathbf r_1\times\mathbf F_1+\mathbf r_2\times\mathbf F_2)}_{\boldsymbol\tau'^{(ext)}} - \mathbf b\times(\mathbf F_1+\mathbf F_2).$$

4. Ou seja, de forma geral,

$$\boldsymbol\tau_{O'} = \boldsymbol\tau'^{(ext)} - \mathbf b\times\mathbf F^{(ext)}.$$

Se a resultante das forças externas não se anula, o segundo termo depende de $\mathbf b$, e portanto o torque muda conforme o ponto escolhido. Mas, se $\mathbf F^{(ext)}=0$, esse termo desaparece para qualquer $\mathbf b$, e

$$\boldsymbol\tau_{O'} = \boldsymbol\tau'^{(ext)} \quad \text{(o mesmo valor, qualquer que seja o ponto de referência).}$$

5. O caso particular mais importante de $\mathbf F^{(ext)}=0$ é justamente quando $\mathbf F_2=-\mathbf F_1\equiv-\mathbf F$: duas forças de mesma intensidade, direções opostas, aplicadas em pontos distintos. Esse par recebe o nome de **binário** (ou conjugado). Segue do passo 4 que, nesse caso, o valor do torque não se altera ao trocarmos o ponto de referência escolhido, seja ele qual for.

6. Tomando o ponto de aplicação de uma das forças como referência, só a outra força contribui para o torque, e sua magnitude é $\tau=Fb$, onde $b$ — o **braço do binário** — é o afastamento entre as retas-suporte paralelas das duas forças (e não a distância entre os pontos de aplicação).

## Resultado

$$\boxed{\mathbf F^{(ext)}=0 \ \Longrightarrow\ \boldsymbol\tau_{O'}=\boldsymbol\tau'^{(ext)}\ \ \text{(independe do ponto)}, \qquad \tau_{\text{binário}} = Fb}$$

![Resultado](resultado.png)

O diagrama mostra o haltere com as duas massas, a barra que as une e um binário $\mathbf F,-\mathbf F$ aplicado em dois pontos diferentes: o braço de alavanca $b$ é a distância perpendicular entre as duas linhas de ação, e o torque $Fb$ resulta idêntico ao ser recalculado a partir de três pontos de referência distintos (marcados na figura).

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
