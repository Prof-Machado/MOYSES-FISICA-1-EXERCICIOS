# **EXEMPLO 4.9 · O CAVALO PUXANDO UMA PEDRA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 4 (Os princípios da dinâmica), Seção 4.5 (Conservação do momento e 3ª lei de Newton), Exemplo 6, p.78. Ilustração do próprio Newton para a 3ª lei.

## Enunciado

Um cavalo puxa, por meio de uma corda, uma pedra ao longo de uma estrada horizontal. Considerando apenas as forças horizontais (as forças-peso e as reações normais de contato, verticais, não afetam a discussão), identifique todos os pares ação-reação envolvidos — na corda, no cavalo e na pedra, incluindo o atrito de cada um com o chão — e mostre que, se o conjunto se move com velocidade constante (ou está em repouso), todas essas forças têm a mesma magnitude.

## Solução

1. Há, ao todo, quatro pares ação-reação horizontais em jogo:

   **(a) Corda–cavalo:** o cavalo exerce sobre a corda a força de tração $\mathbf{F}_c$ (esforço muscular, transmitido à corda); pela 3ª lei, a corda exerce sobre o cavalo a reação $-\mathbf{F}_c$ ("a corda puxa o cavalo para trás").

   **(b) Corda–pedra:** a corda, esticada, exerce sobre a pedra a força $\mathbf{F}_p$; a pedra, pela 3ª lei, exerce sobre a corda a reação $-\mathbf{F}_p$.

   **(c) Cavalo–estrada (atrito):** o cavalo empurra o chão para trás com os cascos, exercendo força $-\mathbf{F}_a'$ sobre a estrada; pela 3ª lei, a estrada reage empurrando o cavalo para a frente com força $\mathbf{F}_a'$ — é esse atrito que de fato propele o cavalo (como caminhar: empurramos o chão para trás e ele nos impulsiona para a frente; por isso é mais difícil andar sobre gelo).

   **(d) Pedra–estrada (atrito):** como a pedra está sendo arrastada para a frente, o atrito da estrada sobre ela, $-\mathbf{F}_a$, se opõe ao movimento (aponta para trás); pela 3ª lei, a pedra exerce sobre a estrada a reação $\mathbf{F}_a$, para a frente.

2. Aplicando a 2ª lei de Newton ao cavalo (massa $m_c$, aceleração $a_c$), cuja única força horizontal resultante é a soma do empurrão do chão com a reação da corda:

$$F_a'-F_c=m_c a_c$$

3. Aplicando a 2ª lei à corda (massa $m_{c0}$, aceleração $a_{c0}$), puxada pelo cavalo de um lado e pela pedra do outro:

$$F_c-F_p=m_{c0}a_{c0}$$

4. Aplicando a 2ª lei à pedra (massa $m_p$, aceleração $a_p$), puxada pela corda e freada pelo atrito com a estrada:

$$F_p+F_a=m_p a_p$$

5. Se cavalo, corda e pedra se movem solidariamente, com a mesma aceleração comum $a_c=a_{c0}=a_p=a$ — em particular, no regime de movimento retilíneo uniforme ou de repouso, em que $a=0$ — as três equações acima mostram imediatamente que

$$F_a'=F_c=F_p=F_a$$

isto é, todas as forças horizontais envolvidas têm a mesma magnitude nesse regime (o equilíbrio estático é apenas o caso particular $a=0$).

6. Em particular, se a corda tiver massa desprezível ($m_{c0}\to0$), a equação do item 3 mostra que $F_c=F_p$ sempre — mesmo quando o sistema acelera —, o que justifica a simplificação usual de tratar fios e cordas "sem massa" como meros transmissores de força, sem alterar sua magnitude ao longo do fio.

## Resultado

$$\boxed{F_a'=F_c=F_p=F_a\ \ \text{(repouso ou movimento retilíneo uniforme)}}$$

![Resultado](resultado.png)

## Observação

Este exemplo é qualitativo, com equações gerais (sem valores numéricos atribuídos às massas ou acelerações) — o valor didático está na identificação dos quatro pares ação-reação. A imagem acima é um diagrama esquemático simples (redesenhado, não copiado da figura do livro) localizando as forças horizontais de cada par; não há `solucao.py` nesta pasta.

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
