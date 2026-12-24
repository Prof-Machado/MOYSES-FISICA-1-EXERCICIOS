# **EXEMPLO 6.2 · CONSERVAÇÃO DA ENERGIA NO PÊNDULO E NA MONTANHA-RUSSA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 6 (Trabalho e Energia Mecânica), Seção 6.2 (Trabalho e Energia), Exemplo 2, p.109-110.

## Enunciado

Um pêndulo simples, na ausência de atrito e de resistência do ar, oscila indefinidamente entre dois pontos extremos de mesma altura. Da mesma forma, um carrinho de montanha-russa, idealizado sem atrito, percorre uma pista com subidas e descidas, voltando sempre à mesma altura de onde partiu após passar pelos trechos mais baixos. Discuta qualitativamente, em ambos os casos, como a energia mecânica se conserva, identificando onde ela é puramente potencial e onde é puramente cinética.

## Solução

1. Em ambos os sistemas, a única força que realiza trabalho (desprezados atrito e resistência do ar) é o peso, que é conservativa. Logo, pela mesma conclusão do Exemplo 6.1, a energia mecânica total $E=T+U$ se conserva ao longo de todo o movimento.

2. No pêndulo, chamo de $A$ e $C$ os dois pontos extremos da oscilação (mesma altura, nos dois lados) e $B$ o ponto mais baixo, no fundo do arco. Em $A$ e em $C$ o fio está momentaneamente na posição de maior desvio angular, a velocidade do pêndulo se anula ($v=0$), e toda a energia está armazenada na forma potencial: $E=U_{\max}$. Em $B$, o ponto mais baixo da trajetória, a altura é mínima e a energia potencial é mínima; como $E$ é constante, a energia cinética ali é máxima: $E=T_{\max}$.

3. Entre esses extremos, à medida que o pêndulo desce de $A$ para $B$, a energia potencial vai se convertendo continuamente em energia cinética (o pêndulo acelera); de $B$ para $C$, o processo se inverte, e a energia cinética volta a se converter em potencial (o pêndulo desacelera), até parar momentaneamente em $C$ — simétrico de $A$. O movimento se repete indefinidamente, oscilando entre $A$ e $C$ através de $B$.

4. Na montanha-russa, o raciocínio é análogo, mas com papéis invertidos entre topo e vale: o carrinho parte do repouso (ou quase) de uma altura $h$, no alto de uma subida, onde a energia é puramente potencial. Ao descer para um "vale" da pista, a altura diminui e a velocidade aumenta, convertendo energia potencial em cinética; no ponto mais baixo do vale, a energia cinética é máxima. Subindo novamente, o processo se inverte, e — idealmente, sem atrito — o carrinho volta a atingir a mesma altura $h$ inicial, onde a energia volta a ser puramente potencial, e o ciclo pode se repetir indefinidamente ao longo de vales sucessivos.

5. Em ambos os casos, a conversão entre $U$ e $T$ é contínua e recíproca: a soma $E=T+U$ nunca muda, apenas a forma como essa quantidade fixa se distribui entre as duas parcelas, de acordo com a altura instantânea do corpo. Isso ilustra, de modo qualitativo, por que a energia potencial recebe esse nome: ela representa uma capacidade "armazenada" de realizar trabalho, pronta para se converter em movimento (energia cinética) assim que o vínculo geométrico do sistema (o fio do pêndulo, o trilho da montanha-russa) permitir.

## Resultado

$$\boxed{E = T + U = \text{constante}, \quad U_{\max}\ (\text{pontos extremos, } v=0)\ \longleftrightarrow\ T_{\max}\ (\text{ponto mais baixo})}$$

## Observação

Este exemplo é puramente descritivo no livro, sem valores numéricos de massa, altura, comprimento do pêndulo ou amplitude a plotar; não há `solucao.py` nesta pasta.

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
