# **EXEMPLO 11.1 · DISCO QUE GIRA PRESO A UM FIO QUE É PUXADO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11 (Momento Angular), exemplo do texto.

## Enunciado

Uma pecinha de massa $m$ gira sem atrito sobre o tampo horizontal de uma mesa, descrevendo uma trajetória circular de raio $r$ em torno de um furo central $O$. Um fio preso à pecinha passa por esse furo e é mantido esticado por alguém que o puxa, devagar, por baixo da mesa. Como a tração do fio aponta sempre para $O$, ela não produz torque algum em relação a esse ponto, e o momento angular da pecinha em torno de $O$ permanece constante enquanto o raio é reduzido lentamente. Pergunta-se como a velocidade (linear e angular) da pecinha se relaciona com o raio nesse processo, e qual o papel do momento de inércia $I=mr^2$ nessa história.

## Solução

1. A força que o fio exerce sobre a pecinha mantém-se sempre dirigida ao furo $O$ — é, portanto, uma força central relativa a $O$. Como o torque de uma força central em torno do próprio centro é nulo ($\boldsymbol\tau = \mathbf r\times\mathbf F=0$ quando $\mathbf F$ é paralela a $\mathbf r$), o momento angular $l$ da pecinha em relação a $O$ não muda ao longo de todo o processo.

2. Enquanto a pecinha descreve o círculo de raio $r$ com rapidez $v$, a tração do fio tem de fornecer exatamente a força centrípeta necessária para essa trajetória:

$$F = \frac{mv^2}{r}.$$

3. Suponho agora que a pessoa que segura o fio o puxe aos poucos, de modo que o raio diminua de uma quantidade pequena $\mathrm dr$ (negativa) e a rapidez mude de $\mathrm dv$. Pelo teorema trabalho–energia cinética, a variação de energia cinética da pecinha iguala o trabalho feito pela tração nesse deslocamento radial:

$$\mathrm dT = \frac{1}{2}m(v+\mathrm dv)^2-\frac12 mv^2 \approx mv\,\mathrm dv, \qquad \mathrm dW = -F\,\mathrm dr = -\frac{mv^2}{r}\,\mathrm dr.$$

4. Igualando $\mathrm dT=\mathrm dW$ e simplificando o fator comum $m$:

$$v\,\mathrm dv = -\frac{v^2}{r}\,\mathrm dr \ \Longrightarrow\ r\,\mathrm dv + v\,\mathrm dr = 0 \ \Longrightarrow\ \mathrm d(vr) = 0.$$

5. Logo o produto $vr$ não varia — e como $l=mvr$, essa é exatamente a afirmação de que o momento angular $l$ se conserva, como já era esperado pelo argumento do torque nulo no passo 1. Em particular, à medida que $r$ diminui, $v$ cresce na mesma proporção inversa, mantendo $vr$ fixo.

6. Convém agora escrever $l$ usando a velocidade angular $\omega$, pela relação $v=\omega r$:

$$l = mvr = m(\omega r)r = (mr^2)\,\omega \equiv I\,\omega, \qquad I \equiv mr^2.$$

A grandeza $I$ é o **momento de inércia** da pecinha em relação a $O$: ela desempenha, para a rotação, o papel que a massa $m$ desempenha na translação, já que $l=I\omega$ é a réplica rotacional de $p=mv$.

7. Também a energia cinética se escreve nessa linguagem:

$$T = \frac12 mv^2 = \frac12 m\omega^2r^2 = \frac12 I\omega^2,$$

novamente em analogia direta com $T=\frac12 mv^2$ da translação.

8. Como a conservação do momento angular equivale a $I\omega=\text{const.}$, reduzir o raio reduz $I=mr^2$ e, para compensar, $\omega$ tem necessariamente que aumentar — é o mesmo efeito, em escala pequena, que faz um patinador girar mais depressa ao recolher os braços.

## Resultado

$$\boxed{l = I\omega = mr^2\omega = \text{constante}}$$

![Resultado](resultado.png)

O gráfico mostra, para um valor fixo de $l$, como a velocidade angular $\omega(r)=l/(mr^2)$ cresce rapidamente (lei $1/r^2$) à medida que o fio reduz o raio da trajetória circular, mantendo o produto $I\omega$ constante (linha tracejada horizontal no painel inferior).

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
