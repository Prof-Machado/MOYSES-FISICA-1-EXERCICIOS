# **EXEMPLO 5.3 · SISTEMA DE DUAS POLIAS E DOIS FIOS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5 (Aplicações das leis de Newton), Seção 5.3 (Exemplos de aplicação), Exemplo 3, p.91-92.

## Enunciado

Uma massa $m_1$ é suspensa diretamente por um fio que passa sobre uma polia fixa; a outra extremidade desse fio sustenta uma segunda polia, móvel, em torno da qual passa um segundo fio cujas duas extremidades estão presas ao suporte, e da qual pende uma massa $m_2$. Todas as polias e fios têm massa desprezível e giram/deslizam sem atrito. Determine a aceleração do sistema e a tração dos fios, e encontre a condição de equilíbrio.

## Solução

1. O sistema tem duas partes móveis: a massa $m_1$ (presa diretamente ao primeiro fio) e o conjunto formado pela massa $m_2$ com a polia móvel (presos ao segundo fio, que passa por essa polia).

2. Como as polias são de massa desprezível, a tração é a mesma nos dois lados de cada fio que passa por uma delas. Chamo de $T$ a tração comum ao fio que sustenta $m_1$ e que também passa pela polia móvel — a mesma tração age, portanto, nos dois segmentos do fio que seguram a polia móvel (logo com força total $2T$ sobre o conjunto $m_2$+polia).

3. Tomo o sentido positivo das acelerações como "para cima". A equação de movimento da massa $m_1$ é

$$T-m_1g=m_1a$$

4. Para achar a aceleração de $m_2$, uso o vínculo geométrico do fio que passa pela polia móvel: se $\ell_1$ e $\ell_2$ são os comprimentos dos trechos de fio, a soma $\ell_1+2\ell_2$ é constante (comprimento total do fio, fixo). Derivando duas vezes no tempo,

$$\ddot\ell_1+2\ddot\ell_2=0$$

e, como $\ddot\ell_1$ é (a menos de sinal) a aceleração $a$ de $m_1$, segue que a aceleração de $m_2$ é $-a/2$: se $m_1$ sobe de uma certa distância, $m_2$ desce de metade dessa distância.

5. A equação de movimento do conjunto $m_2$+polia móvel, sujeito ao peso $m_2g$ (para baixo) e às duas trações $T$ (para cima), com aceleração $-a/2$, é

$$2T-m_2g=-m_2\frac{a}{2}$$

6. Agora tenho duas equações lineares nas duas incógnitas $a$ e $T$. Da equação de $m_1$, $T=m_1(g+a)$. Substituindo na equação de $m_2$:

$$2m_1(g+a)-m_2g=-\frac{m_2}{2}a$$

$$2m_1g+2m_1a-m_2g+\frac{m_2}{2}a=0\ \Longrightarrow\ a\left(2m_1+\frac{m_2}{2}\right)=(m_2-2m_1)g$$

$$a\cdot\frac{4m_1+m_2}{2}=(m_2-2m_1)g\ \Longrightarrow\ a=\frac{2(m_2-2m_1)}{4m_1+m_2}g$$

7. Voltando a $T=m_1(g+a)$ e simplificando (somando as frações com denominador comum $4m_1+m_2$):

$$T=m_1g\left(1+\frac{2(m_2-2m_1)}{4m_1+m_2}\right)=m_1g\cdot\frac{4m_1+m_2+2m_2-4m_1}{4m_1+m_2}=\frac{3m_1m_2}{4m_1+m_2}g$$

8. O sistema fica em equilíbrio ($a=0$) exatamente quando $m_2-2m_1=0$, ou seja

$$m_1=\frac{m_2}{2}$$

Isso mostra que o arranjo de polias reduz à metade o peso necessário para equilibrar $m_2$ — uma vantagem mecânica de fator $2$. Generalizando o argumento do vínculo para um sistema com $n$ polias móveis em cascata, a vantagem mecânica cresce em proporção direta com o número de polias, segundo $m_1=m_2/2^n$.

## Resultado

$$\boxed{a=\frac{2(m_2-2m_1)}{4m_1+m_2}g\ ,\qquad T=\frac{3m_1m_2}{4m_1+m_2}g\ ,\qquad \text{equilíbrio em }m_1=\frac{m_2}{2}}$$

![Resultado](resultado.png)

O gráfico mostra $a/g$ em função da razão $x=m_2/m_1$, evidenciando a troca de sinal (de $m_1$ descendo para $m_1$ subindo) exatamente em $x=2$.

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
