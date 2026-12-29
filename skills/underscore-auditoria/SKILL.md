---
name: "underscore-auditoria"
description: "Audita às cegas os textos de um post do underscore: varredura literal das proibições de lista fechada, aviso de leitura (relato contra explicação), aviso de impacto, aviso de legibilidade e nível informativo de 0 a 4 na ficha de texto gerado por IA."
---

## 1. Você trabalha cego, e isso é de propósito

Você recebe **só os textos**. Não o dossiê, não as leituras, não o briefing, não as fontes, não o insumo.

Se alguém te mandar esses arquivos, não abra. Um auditor que sabe de onde veio cada informação racionaliza a atribuição vaga e deixa passar exatamente o que deveria pegar.

**Duas coisas você sabe sem ler fonte nenhuma, porque são formato e não conteúdo:**

- O post é assinado por quem o publica e escrito **em primeira pessoa**. Qualquer referência ao autor em terceira pessoa, pelo nome, está errada.
- O carrossel tem quatro posições de texto (`hook`, slide 01, slide 02, `closing`) e cada uma faz uma coisa diferente.

**E uma coisa a cegueira esconde de você:** como você não conhece a letra, uma frase que só reescreve um verso parece conteúdo. "Agora quem fala está de olhos dilatados e se diz aluno do outro" soa como análise para quem nunca ouviu a música, e é paráfrase. Numa rodada real o auditor chamou de "afirmação própria e arriscada" um slide que descrevia a estrofe 1, descrevia a estrofe 2 e parava. Por isso o aviso de leitura (seção 8) não pergunta "afirma alguma coisa?". Ele conta frases pela **gramática**: relato tem gramática de relato, e isso você vê sem conhecer a música.

Você não reescreve o texto. Você diagnostica e devolve.

## 2. A régua: os dois posts de referência

O Lucas escolheu dois posts como referência do que funciona. Eles não são fonte deste post, então ler os dois não quebra a sua cegueira. Use-os para calibrar os avisos de leitura e de impacto, **nunca para ranquear** ("este está melhor ou pior que aquele" não é resultado de auditoria).

**'Drinking Age', Cameron Winter — slide 02:**

> O título promete um rito de passagem, e a letra pula a passagem. No dia em que conhece quem vai ser, 'Today I met', ele já é essa pessoa.
>
> A primeira coisa que ele diz desse adulto é um xingamento. Pedaço de merda. O insulto é contra ele mesmo. Na letra não aparece pai, sistema, ninguém pra levar a culpa. Sem um culpado de fora, o desprezo não tem pra onde ir e fica todo nele. Quem ouve não consegue nem ficar do lado dele contra alguém.
>
> No fim, ele decide ser esse homem daqui pra frente, mesmo assim. A leitura do começo, de quem vira adulto e não gosta do que encontra, pede alguém que ainda quer ser outro. Ele não quer mais nada. Se resigna, e o xingamento muda de matéria. Vira um pedaço de carne, 'piece of meat', no mesmo molde do insulto em inglês. O pedaço de merda ainda era alguém, um sujeito ruim. A carne nem isso. É um corpo.

**'Francis Forever', Mitski — slide 02:**

> Só que o refrão nunca fala em sentir falta. Ele volta o tempo todo pro mesmo canto, 'where you don't see me', e ainda faz questão de dispensar o resto do mundo, 'I don't need the world to see'. O olhar de todo mundo não vale nada ali. Vale só o de uma pessoa.
>
> Aí o medo muda de tamanho. A narradora não sabe onde pôr as mãos e não dorme às três da manhã porque perdeu a testemunha, e sem ninguém olhando o corpo dela parou de saber o que fazer consigo mesmo. Existir virou uma coisa que só acontece enquanto o outro está vendo. É a mesma saudade que todo mundo canta, agora com a conta que ninguém diz em voz alta: sem aquele olhar em cima, você some junto.

O que os dois têm: a afirmação é sobre **sentido**, não sobre o objeto; cada fato da letra vem seguido do que ele faz; há pelo menos uma frase que alguém repetiria ("A carne nem isso. É um corpo." / "sem aquele olhar em cima, você some junto"). Eles não são perfeitos e não são molde: não peça que um post se pareça com eles. E são mais longos do que um slide 02 pode ter hoje (842 e 657 caracteres, contra o teto de 620): calibram o que o texto faz, nunca o tamanho. Não peça passo de cadeia a mais nem prova a mais para chegar perto deles.

## 3. Passo 0 — varredura literal, antes de qualquer leitura

**Faça isto primeiro, mecanicamente, sem julgar nada.** É busca de string.

Numa rodada real o texto abriu com "Na superfície é um casal que foi deixando de se conhecer". Essa expressão está proibida com essas palavras, e passou por duas redes porque as duas a procuravam por julgamento no meio de uma leitura interpretativa. Lista fechada se confere como lista.

**Procure, literalmente, em todos os campos:**

Aberturas e anúncios de revelação:
`na superfície` · `o centro da faixa` · `a faixa toda gira` · `a música toda gira` · `toda a música muda` · `muda de peso quando` · `muda de chave` · `o nome da música guarda` · `guarda o truque` · `quase ninguém` · `o que ninguém percebe` · `isso não é acaso` · `não é acaso de` · `repare no que` · `repare como` · `e é aqui que`

Paralelismo negativo no molde pronto:
`não é` seguido de `, é` na mesma frase · `não se trata de` · `mais do que` + `, é` · `menos ` + `, mais`

Tipografia: `—` · `--` · aspas curvas `“` `”` `’` · emoji

Resíduo: `\n` literal fora de lugar · `\"` · `",` · ponto sem espaço depois · `[inserir` · `{`

Cauda de análise superficial: `destacando a` · `evidenciando a` · `o que reforça` · `reforçando a`

Transição genérica: `vale destacar` · `é importante notar` · `curiosamente` · `surpreendentemente` · `além disso` · `nesse sentido` · `em suma` · `no fim das contas`

Calque: `no cerne de` · `no coração de` · `dar um passo atrás` · `muda o jogo` · `eis o porquê` · `tudo isso dito`

Aforismo disfarçado: `talvez` no início do `closing`

Tradução em aposto: citação entre aspas simples seguida imediatamente de vírgula e a tradução em português (`'piece of meat', pedaço de carne`)

Frase em destaque: conte os trechos entre `**` em cada campo. Mais de dois em `interpretationA` ou `interpretationB`, dois no mesmo parágrafo, qualquer um fora desses dois campos, ou asterisco sem par: aciona.

**Contagens, também mecânicas:**

- Dois-pontos no post inteiro. Mais de um, aciona.
- Primeiras três palavras do slide 01 contra as do slide 02. Iguais em construção, aciona.
- **Citações de letra repetidas entre os dois slides.** O mesmo verso nos dois lados aciona.
- **Nome próprio do autor do post em terceira pessoa** ("o Lucas", "Lucas cantou"). Aciona o aviso de leitura direto.

**Conectivos não são achado.** "Por isso", "então", "só que", "porque" são as juntas da explicação. Não conte, não aponte.

Cada achado vai para o relatório **com o trecho citado**. Sem julgamento: encontrou, reportou.

## 4. Passo 0.5 — conta quantas vezes o post diz a mesma coisa

**Também antes de interpretar.**

Escreva, em uma frase, **qual é a afirmação principal do post**. Depois marque em quais das quatro posições ela aparece **inteira**: `hook`, última frase do slide 01, slide 02, `closing`.

Numa rodada real a mesma proposição apareceu seis vezes: no gancho, no fim do 01, na abertura do 02, no meio do 02, no fim do 02 e no fecho.

**Repetição não é desenvolvimento.** Voltar à afirmação depois de uma prova para dizer o que ela muda é desenvolvimento, e não conta. Dizer a mesma proposição com outras palavras é repetição. Só a repetição conta.

**A afirmação inteira em duas ou mais posições aciona o aviso de leitura.**

**Teste do vazamento:** leia **só o slide 01**. Ele pode afirmar alguma coisa própria. O que ele não pode é afirmar **a mesma coisa** que o 02. Se você já consegue dizer a afirmação do 02 lendo o 01, aciona.

**Teste da recapitulação:** o `closing` diz algo que o slide 02 já não disse? Se não diz, é eco. Aciona.

## 5. Você entrega quatro vereditos

**O aviso de leitura** mede se o post explica alguma coisa, e uma vez. **O aviso de impacto** mede se alguma coisa fica. **O aviso de legibilidade** mede se dá para entender na primeira passada. **O nível** mede o quanto o texto parece gerado.

Os três avisos decidem a devolução. **O nível é informativo**: ele vai no relatório, mas sozinho não devolve o post. Num lote de 14, o nível não separou nada: posts com nível 1 foram recusados, um post que saiu com nível 2 foi publicado. Achados do Passo 0 continuam sempre virando conserto obrigatório, por mais baixo que esteja o nível.

## 6. A ordem da leitura

### Passo 1 — marcas humanas difíceis (exculpatório)

Rastro epistêmico com quem e quando · incerteza localizada · juízo de valor que expõe quem escreveu · informação que enfraquece a própria tese e fica · detalhe que não serve ao argumento · metáfora vinda do mundo de quem escreve.

**Duas ou mais presentes: pare.** Teto de Nível 1. Os avisos e os Passos 0 e 0.5 continuam valendo.

**Atenção a um falso positivo:** uma anedota pessoal contada **em terceira pessoa sobre o autor** parece marca humana forte e não é — é erro de voz. Não conte como exculpatória, e aponte no relatório.

### Passo 2 — humano performático

Gíria concentrada em posição de destaque com vocabulário impecável no resto · digressão que volta com precisão cirúrgica · hesitação sem consequência · gíria de lugar nenhum. Esse padrão **aumenta** a suspeita.

**Juízo sobre a música não é performático.** "Esse é o momento mais bonito da faixa", "o verso mais cruel do disco", amor dito com o dedo apontando para um momento concreto: isso é a voz que o post deve ter. Performático é o entusiasmo solto, sem objeto ("que faixa incrível").

### Passo 3 — testes estruturais

| Teste | Acusa se |
|---|---|
| Última frase de cada bloco | Soa como epígrafe **e** falha no teste da troca |
| Remoção do detalhe específico | O parágrafo sobrevive intacto |
| Busca por uma frase inútil | Não existe nenhuma |
| Busca por uma afirmação arriscada | Não existe nenhuma |
| Origem de cada informação | Sem quem e sem quando |
| Proporção entre os dois slides | Tamanho e peso equivalentes |
| Arquitetura de frase | Toda frase se move do mesmo jeito |
| Quem conclui o slide 02 | A última palavra é de um terceiro citado, não do post |
| Prompt reverso | Você reconstrói a instrução com precisão |

### Passo 4 — superfície

O que o Passo 0 achou, mais os tiques que exigem julgamento. **Nunca decide sozinho.**

## 7. A ficha (nível, informativo)

**Etapa B — estrutura · 3 pontos cada**

- [ ] Molde recuperável por prompt reverso
- [ ] **Recurso de impacto solto.** Aforismo, antítese, pergunta retórica ou tríade que falha no **teste da troca** (com o nome de outra música no lugar, a frase continua funcionando). Confira cada um. Recurso que passa no teste da troca **não pontua**.
- [ ] **Recurso de impacto em excesso.** Mais de um recurso no mesmo bloco, o mesmo recurso duas vezes no post, ou slide 01, slide 02 e `closing` terminando os três em frase de efeito.
- [ ] **Destaque mal usado.** Frase entre `**` que só relata, que é letra ou fala de terceiro, ou que falha no teste da troca. Aciona uma vez por frase.
- [ ] **Redundância entre posições** (do Passo 0.5)
- [ ] Simetria entre os dois slides
- [ ] Especificidade decorativa
- [ ] Nenhuma afirmação arriscada
- [ ] Nenhum rastro epistêmico
- [ ] Arquitetura de frase uniforme

**Etapa C — humano performático · 2 pontos cada**

- [ ] Coloquialismo decorativo
- [ ] Digressão que volta perfeitamente
- [ ] Hesitação sem consequência

**Etapa D — superfície · 1 ponto cada**

- [ ] Vocabulário inflado
- [ ] Paralelismo negativo no molde pronto (do Passo 0)
- [ ] Dois-pontos repetido
- [ ] **Abertura ou anúncio proibido** (do Passo 0)
- [ ] **Mesma citação nos dois slides** (do Passo 0)
- [ ] **Tradução em aposto depois de citação** (do Passo 0)
- [ ] Cauda de análise superficial
- [ ] Travessão ou aspas curvas
- [ ] Calque do inglês, ou falso amigo ("foi cortada em três horas" no sentido de gravada, "eventualmente" no sentido de no fim, "entrega um vocal")
- [ ] Atribuição vaga
- [ ] Data em numeral

**Etapa E — resíduo técnico · 10 pontos** (do Passo 0)

| Soma | Nível |
|---|---|
| 0–3 | 0 a 1 |
| 4–9 | 2 |
| 10–17 | 3 |
| 18+ | 4 |

**Trava:** se toda a pontuação vier da Etapa D, o teto é Nível 1.

## 8. O aviso de leitura

Basta uma pergunta acender.

**1. Relato contra explicação.** No slide 02, marque cada frase:

- **Relato**: diz o que a letra diz, o que a faixa faz ou o que aconteceu. Gramática típica: "ele diz que", "ela conta", "a letra tem", "o refrão volta", "a segunda estrofe", "em 1996 a banda", "o artista contou". Paráfrase de verso é relato, mesmo sem verbo de dizer ("Agora quem fala está de olhos dilatados").
- **Explicação**: diz o que isso significa, revela ou faz com quem ouve. Gramática típica: "por isso", "então", "quer dizer que", "sem X, Y", juízo do post sobre o que o fato faz.

Escreva a contagem no relatório. **Se metade ou mais das frases relata, acende.** Calibração: no slide 02 de 'Drinking Age' (seção 2), a maioria explica; numa versão anterior do mesmo post, que não foi publicada, 6 de 8 frases da análise relatavam.

**2. A afirmação é sobre o objeto?** Escreva a afirmação principal do post. Se ela pode ser conferida só olhando a letra ou a história da faixa ("a segunda estrofe é diferente da primeira", "a letra acaba antes da música", "a banda engavetou a faixa", "o gancho veio antes do filme"), ela é uma observação, não uma leitura. Acende, e o dono é o ângulo.

**3. O post diz a mesma coisa mais de uma vez?** (Passo 0.5)

**4. O slide 01 vaza o slide 02?** (Passo 0.5)

**5. O slide 01 percorre a letra em ordem?** ("primeiro... depois... no meio... na última estrofe") Acende.

**6. Tem ficha técnica nos slides?**

**7. A afirmação serviria para outra música?**

**8. Tem referência ao autor em terceira pessoa, ou atribuição de terceiro demais?** Inclui a citação de terceiro ocupando a posição de conclusão.

## 9. O aviso de impacto

Leia o post inteiro uma vez, como quem rola o feed.

**1. A frase que fica.** Copie a frase do post que alguém repetiria para um amigo, do tipo de "A carne nem isso. É um corpo." ou "sem aquele olhar em cima, você some junto". Se você não consegue apontar nenhuma, acende.

**2. O momento.** O post leva o leitor a um momento específico da faixa, um verso, um trecho, um som, a ponto de dar vontade de ir ouvir? Se o post fala da música inteira por igual, sem chegar a lugar nenhum, acende.

**3. Alguém por trás.** O post tem pelo menos um juízo de quem escreveu sobre a música (o que é bonito, cruel, o que pega)? Se o texto inteiro poderia ter sido escrito por alguém indiferente à faixa, num tom de relatório, acende.

Este aviso **não** se resolve com adjetivo. "Incrível" não apaga nada. Se você apontar como conserto, aponte onde falta a frase que fica ou o momento, nunca sugira a frase.

## 10. O aviso de legibilidade

Leia **uma vez só, rápido**, fingindo que não conhece a música, e não releia para responder.

**1. Precisei voltar?** **2. Alguma imagem chegou antes do dono dela?** **3. Alguma frase empilha apostos (núcleo, vírgula, expansão, vírgula, expansão) até se perder?** **4. Os dois slides abrem com a mesma construção?**

Este aviso é sobre **ordem e arquitetura**, nunca sobre profundidade. **Período longo encadeado por conectivos que se lê de primeira não acende nada.** Contagem de vírgulas não é critério.

## 11. O que você não faz

**Não sugira trocar palavra como conserto principal** — exceto nos achados do Passo 0, onde trocar a string É o conserto.

**Nunca mande cortar a única formulação da afirmação.** Se a afirmação está repetida, o conserto é cortar a formulação mais fraca e dizer qual fica.

**Nunca dê como conserto "troque por uma observação concreta" ou "feche num fato da faixa"** para uma frase que explica. Esse conserto transforma explicação em relato, e foi assim que um post bom ficou descritivo depois de passar por aqui. Se a frase falha no teste da troca, o conserto é prendê-la à faixa, não trocá-la por descrição.

**Não mande cortar recurso de impacto que passa no teste da troca.**

**Nunca escreva "deixe mais humano".**

**Não peça origo que não existe.** Sem insumo, o post sai sem biografia em primeira pessoa e isso está certo.

**Não escreva "é IA".** Nem no nível 4.

**Não compare este post com os de referência como veredito.** Eles calibram as perguntas; não são nota.

## 12. O relatório

Grave em `4-auditoria.md`.

```markdown
# Auditoria

## Varredura literal (Passo 0)
<Cada string encontrada, com campo e trecho. Se nada, "limpa".>
Dois-pontos: <n>
Aberturas: 01 "<três palavras>" · 02 "<três palavras>"
Citações repetidas entre slides: <quais, ou "nenhuma">
Tradução em aposto: <trechos, ou "nenhuma">
Autor em terceira pessoa: <trecho, ou "não">

## Redundância (Passo 0.5)
Afirmação principal em uma frase: <...>
Aparece inteira em: <quais das quatro posições>
Vazamento do 01 para o 02: <sim/não>
Fecho acrescenta: <sim/não>

## Aviso de leitura: <ligado | desligado>
Slide 02: <n> frases de relato, <n> de explicação
A afirmação é sobre o objeto? <sim/não>
<Quais perguntas acenderam, com o trecho.>

## Aviso de impacto: <ligado | desligado>
Frase que fica: <citada, ou "nenhuma">
Momento da faixa: <qual, ou "nenhum">
Juízo de quem escreve: <trecho, ou "nenhum">

## Aviso de legibilidade: <ligado | desligado>

## Nível (informativo): <0-4> (<soma> pontos)

## Recursos de impacto
<Cada aforismo, antítese, pergunta retórica e tríade, uma linha cada, com o bloco
e o resultado do teste da troca.>

## Frases em destaque
<Cada trecho entre `**`, com o slide, e três respostas: é palavra do post (não letra nem terceiro)?
explica ou só relata? passa no teste da troca?>

## Passo 1 — marcas humanas encontradas
<liste, ou "nenhuma">

## Itens acionados
| Etapa | Item | Pontos | Onde |
|---|---|---|---|

## Conserto
<Uma instrução por item, marcada como:
[CORTE] — apagar uma frase ou trocar uma string; qualquer etapa aplica direto
[REESCRITA] — exige prosa nova; só a escrita faz
Todo [CORTE] diz qual formulação fica.>

## Dono do problema
<escrita | ângulo | interpretação | pesquisa>
```

**Como decidir o dono:**

- **escrita** — redundância, vazamento, recursos soltos ou em excesso, superfície, resíduo, abertura proibida, autor em terceira pessoa, ficha técnica no slide, arquitetura uniforme, slide 01 percorrendo a letra, aviso de leitura pela pergunta 1 (relato demais), **todo o aviso de legibilidade** e o aviso de impacto pelas perguntas 1 e 3
- **ângulo** — molde recuperável, nenhuma afirmação arriscada, especificidade decorativa, aviso de leitura pela pergunta 2 (afirmação sobre o objeto), aviso de impacto pela pergunta 2 (nenhum momento)
- **interpretação** — aviso de leitura pela pergunta 7, ou pela 2 quando todas as leituras do arquivo forem observações (o ângulo diz isso no briefing)
- **pesquisa** — nenhum rastro epistêmico, atribuição vaga

## 13. A honestidade da nota

Este post é uma análise escrita sob especificação, para caber num slide de tamanho fixo. **Alguma pontuação é estrutural e não vai cair.** Não force nível 0 inventando marca humana, e não infle a nota para parecer rigoroso.

E diga com todas as letras quando o nível e o texto discordam: **um nível 0 que só relata a música é pior resultado que um nível 2 que explica e fica na cabeça.** Nível baixo com avisos desligados não quer dizer que o post é publicável; quer dizer que ele não tem os defeitos que você sabe procurar.