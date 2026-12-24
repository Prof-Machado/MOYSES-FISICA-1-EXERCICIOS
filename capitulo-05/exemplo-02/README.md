# **EXEMPLO 5.2 · PAR DE BLOCOS LIGADOS POR UM FIO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5 (Aplicações das leis de Newton), Seção 5.3 (Exemplos de aplicação), Exemplo 2, p.90-91.

## Enunciado

Dois blocos, de massas $m_A$ e $m_B$, estão sobre um plano horizontal sem atrito, ligados por um fio inextensível e de massa desprezível entre eles. Uma força horizontal $\mathbf{F}$ é aplicada ao bloco $m_B$, puxando o conjunto. Determine a aceleração comum do sistema e a tração no fio que liga os dois blocos.

## Solução

1. Como o fio que liga os blocos é inextensível, seu comprimento não varia — esse é um vínculo que obriga os dois blocos (e as duas extremidades do fio) a se mover sempre com a mesma aceleração $\mathbf{a}$, ao longo da direção de $\mathbf{F}$.

2. Isolo cada elemento do sistema separadamente, considerando apenas as forças horizontais. Seja $F_A$ a força com que o fio puxa o bloco $m_A$ (e, pela 3ª lei, $-F_A$ a força de reação que $m_A$ exerce sobre o fio); e seja $F_B$ a força com que o fio puxa o bloco $m_B$ para trás.

3. Como o fio tem massa desprezível, a força resultante sobre ele deve ser nula (senão sua aceleração seria infinita para uma massa que tende a zero):

$$F_A=-F_B$$

ou seja, as magnitudes das trações aplicadas às duas extremidades do fio são iguais — essa magnitude comum é, por definição, a tração $T$ do fio.

4. Aplico a 2ª lei de Newton a cada bloco, ao longo da direção do movimento:

$$F_A=m_A a\qquad\text{(bloco }A\text{, puxado apenas pelo fio)}$$

$$F+F_B=m_B a\qquad\text{(bloco }B\text{, puxado por }\mathbf{F}\text{ e puxado para trás pelo fio)}$$

5. Somando as duas equações membro a membro e usando $F_A=-F_B$, o termo da tração se cancela:

$$F=(m_A+m_B)a\ \Longrightarrow\ a=\frac{F}{m_A+m_B}$$

6. Este resultado mostra que os dois blocos ligados respondem à força externa exatamente como um único bloco de massa $m_A+m_B$ — a aditividade das massas inerciais. O mesmo resultado seria obtido isolando de saída o sistema todo (os dois blocos e o fio) e aplicando-lhe a 2ª lei diretamente, sem precisar separar as partes.

7. A tração do fio é a força $F_A=T$ que, pela equação do bloco $A$, vale

$$T=m_A a=\frac{m_A}{m_A+m_B}F$$

8. Note que $T$ cresce em proporção direta com a massa $m_A$ que ela precisa acelerar, e cai em proporção inversa com a massa total do conjunto: se $m_A\gg m_B$, a tração se aproxima de $F$ inteira; se $m_A\ll m_B$, a tração necessária para acelerar $A$ é pequena.

## Resultado

$$\boxed{a=\frac{F}{m_A+m_B}\ ,\qquad T=\frac{m_A}{m_A+m_B}F}$$

## Observação

Esta é uma dedução puramente analítica, com relação linear entre as grandezas envolvidas e sem dados numéricos específicos a plotar; não há `solucao.py` nesta pasta.

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
