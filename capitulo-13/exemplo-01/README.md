# **EXEMPLO 13.1 · FORÇA INERCIAL NUM FOGUETE EM ACELERAÇÃO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 13 (Referenciais Não Inerciais), exemplo do texto.

## Enunciado

Uma nave está parada no espaço interplanetário, longe o bastante de qualquer astro para que a atração gravitacional sobre ela seja desprezível; nessas condições, ela funciona como um excelente referencial inercial. Em certo momento os propulsores são acionados, imprimindo à nave uma aceleração constante $\mathbf A$ em relação às estrelas distantes. Pede-se a equação de movimento de um objeto solto dentro da cabine, vista por um tripulante (observador não inercial, solidário à nave), e a comparação dessa situação com a de um elevador real na superfície da Terra, que além da aceleração própria também está sujeito ao campo gravitacional terrestre.

## Solução

1. Enquanto os motores estão desligados, não há força real atuando sobre a nave ($\mathbf F=0$), e ela é um bom referencial inercial: um objeto solto dentro dela permanece em repouso (ou em movimento retilíneo uniforme) em relação à cabine.

2. Ao ligar os propulsores, a nave passa a ter aceleração $\mathbf A$ em relação a um referencial inercial externo (as estrelas fixas, por exemplo). A relação geral entre a aceleração $\mathbf a$ medida no referencial inercial e a aceleração $\mathbf a'$ medida dentro de um referencial não inercial que acelera com $\mathbf A$ é $\mathbf a' = \mathbf a - \mathbf A$; multiplicando por $m$ e usando $m\mathbf a=\mathbf F$ (segunda lei no referencial inercial), obtém-se a lei de Newton "corrigida" para dentro da nave:

$$m\mathbf a' = \mathbf F + \mathbf F_{in}, \qquad \mathbf F_{in}\equiv -m\mathbf A.$$

$\mathbf F_{in}$ é a chamada **força inercial** (ou força fictícia), que só aparece porque o referencial da nave não é inercial.

3. Para um objeto solto dentro da cabine, não há nenhuma força real agindo sobre ele ($\mathbf F=0$, já que a nave está isolada no espaço). Logo, visto de dentro da nave,

$$m\mathbf a' = -m\mathbf A \ \Longrightarrow\ \mathbf a' = -\mathbf A,$$

ou seja: o objeto parece "cair" dentro da cabine com aceleração constante $-\mathbf A$, exatamente como se existisse ali um campo gravitacional uniforme de intensidade $A$, apontando no sentido oposto ao da aceleração da nave — embora não haja nenhum corpo celeste próximo produzindo esse efeito.

4. Em particular, se $A=g$ (aceleração igual à da gravidade na superfície terrestre), tudo o que acontece dentro da nave — a queda dos objetos, a sensação de peso nos pés do tripulante — é indistinguível do que se sentiria parado na Terra. Esse é o conteúdo físico do princípio da equivalência: localmente, não há experiência mecânica capaz de diferenciar uma aceleração uniforme de um campo gravitacional uniforme.

5. Agora comparo com um elevador real, que, além de poder acelerar, também está imerso no campo gravitacional terrestre $\mathbf g$ (apontando para baixo). A força real sobre um passageiro de massa $m$ é o próprio peso $m\mathbf g$; se o elevador acelera com $\mathbf A$ em relação ao solo (referencial aproximadamente inercial), a equação do passageiro no referencial do elevador fica

$$m\mathbf a' = m\mathbf g - m\mathbf A = m(\mathbf g-\mathbf A).$$

6. O "peso aparente" sentido pelo passageiro é proporcional a $|\mathbf g-\mathbf A|$ (é essa a força normal que o piso precisa exercer para impedir a queda relativa):
   - Elevador subindo com aceleração $\mathbf A$ no mesmo sentido do movimento (reduzindo a velocidade na subida ou ganhando velocidade indo para cima): $|\mathbf g-\mathbf A|>g$, o passageiro se sente mais pesado;
   - Elevador freando na subida ou acelerando na descida: $|\mathbf g-\mathbf A|<g$, sensação de peso reduzido;
   - Caso extremo: se o cabo se rompe, o elevador cai livremente com $\mathbf A=\mathbf g$, e $\mathbf a'=0$ — o passageiro flutua dentro da cabine, em aparente ausência de peso, enquanto dura a queda.

## Resultado

$$\boxed{m\mathbf a' = \mathbf F - m\mathbf A \quad\Longrightarrow\quad \text{(nave isolada, } \mathbf F=0\text{): } \mathbf a' = -\mathbf A; \qquad \text{(elevador real): } \mathbf a' = \mathbf g-\mathbf A}$$

![Resultado](resultado.png)

O gráfico mostra o peso aparente $m|\mathbf g-\mathbf A|$ sentido num elevador em função da aceleração vertical $A$ (positiva para cima): ele cresce acima do peso normal $mg$ quando o elevador acelera para cima e cai a zero exatamente em $A=g$, o caso da queda livre.

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```

---
Os enunciados estão resumidos/reescritos; o texto original está no livro.
