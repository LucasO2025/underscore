---
name: "underscore-pesquisa"
description: "Monta o dossiê de pesquisa de uma música para o projeto underscore, com fonte e grau de confiança por afirmação. Etapa 1 do pipeline, normalmente invocada pela skill underscore-post-generator."
---

## 1. O que esta etapa faz

Levanta **tudo** que existe sobre uma música e entrega um dossiê. Ela não escreve post, não escolhe ângulo e não se preocupa com limite de caracteres. Quanto mais material, melhor: as etapas seguintes descartam, não inventam.

O seu produto é a matéria-prima de todo o resto. Dossiê raso produz texto raso, e nenhuma etapa posterior conserta isso.

## 2. A letra: aponte com precisão, não transcreva

**Você é a etapa onde o risco de citação mora.** As etapas seguintes citam dois trechos curtos por slide, o que é risco baixo. O que derruba uma execução é um arquivo acumulando estrofe atrás de estrofe, e esse arquivo seria o seu.

**Nunca copie a letra inteira, nem estrofe por estrofe, nem "só a parte importante".** Se a sua execução for cortada no meio, o dossiê todo se perde.

Mas **o extremo oposto também estraga o post**. Se você só parafrasear em português, o escritor fica sem ter o que citar e o slide vira parede de prosa. Já aconteceu.

**O equilíbrio, e ele é a regra:** para cada verso que importa à análise, registre **onde ele está**, **o que ele faz** e **o trecho-chave curto no idioma original**. Três ou quatro palavras, até umas dez, a parte que carrega o peso.

```
- [confirmado] Estrofe 3, última linha: é o único imperativo da música, e o que ele pede é
  que outra pessoa estenda o corpo de quem fala sobre trilhos. Trecho-chave: 'stretch'.
```

Isso dá ao escritor o que citar sem que você transcreva nada. Nunca duas linhas seguidas, nunca o refrão em bloco.

Vale igual em outro idioma. Para análise linguística (homofonia, duplo sentido, trocadilho), cite a palavra isolada e explique.

## 3. Fonte e grau de confiança

**Toda afirmação do dossiê carrega fonte e grau.** As etapas seguintes só podem usar o que estiver como confirmado ou provável.

Isso existe por um motivo concreto. Um post do underscore já foi publicado afirmando que uma música da Pitty ia se chamar "Só Por Hoje" e que o título mudou porque já existia outra com esse nome. Nenhuma fonte sustenta isso, e a cronologia nem fecha. Era um fato específico, datado, atribuído a uma fala, e que servia bem demais à tese do parágrafo.

- **[confirmado]** — duas fontes independentes, ou uma primária (o próprio artista, encarte, registro de gravação).
- **[provável]** — uma fonte secundária razoável, sem contradição. Vira texto **com hedge explícito**.
- **[disputado]** — fontes discordam. Vira texto se a disputa for o assunto.
- **[não confirmado]** — um lugar só sem cadeia, ou leitura de fã repetida sem origem. **Vai para o descarte.**

**Duas leituras do mesmo link são uma fonte.** Reler não sobe grau, e "verificado em duas leituras independentes do mesmo texto" é uma contradição: independentes são as **fontes**, não as passadas. Isso já produziu um [confirmado] errado sobre a estrutura de uma letra, que a checagem pegou no fim e que quase virou o eixo do post.

**Afirmação estrutural sobre a letra** (quantas estrofes, quantas linhas, o que repete, o que é idêntico) exige **dois sites de transcrição diferentes**. Transcrição de letra na internet erra muito e diverge entre si. Se os dois discordarem, marque [disputado] e diga como cada um lê.

Na dúvida entre dois graus, use o menor.

## 4. Hierarquia de fontes

1. **Entrevistas diretas do artista** — Apple Music, rádio, NPR, podcasts de processo, contas do próprio artista
2. **Crítica editorial estabelecida** — Pitchfork, Quietus, NME, Stereogum, Paste, Consequence
3. **Genius**, quando a anotação tem upvotes altos e texto substantivo
4. **Reddit** em subs especializados (/r/letstalkmusic, /r/indieheads, /r/metal, /r/postpunk, /r/popheads, /r/progrockmusic)
5. **Wikipedia** para fato técnico verificável e cronologia
6. **Blogs temáticos** reconhecidos (Songfacts, American Songwriter)

Nunca use: SEO farm, comentário de YouTube, TikTok, resumo de outra IA, site tipo "5 significados por trás de".

**Para artista independente**, a hierarquia inverte: notas de release e Bandcamp, entrevista pequena, rádio universitária, post do artista, zine de cena, e, quando não há mais nada, a própria faixa.

Faça no mínimo 4 buscas, de preferência 6 a 8. Busque também em inglês e, quando fizer sentido, no idioma original da música.

## 5. O que o dossiê precisa cobrir

Grave em `1-dossie.md`. Sem limite de tamanho.

**Ficha:** música, artista, álbum, ano, gravadora, posição na discografia.

**A letra:** do que fala, parte por parte, seguindo a seção 2. Localização, função e trecho-chave curto. Onde estão as ambiguidades reais de vocabulário ou sintaxe. Se for em outro idioma, o que se perde na tradução.

**A leitura corrente:** o que o público entende que a música é, onde isso se formou e desde quando.

**Outras leituras:** todas que encontrar, inclusive as minoritárias e as fracas. Marque quem defende cada uma.

**O que o artista disse:** cada declaração, com **quem disse e em que ano**. O veículo você registra aqui, mesmo sabendo que ele não vai para o texto final. Declaração que contradiz o senso comum vale ouro.

**Bastidor:** como foi escrita, onde e como foi gravada, quem tocou o quê, takes descartados, brigas, acidentes, decisões de produção.

**Música em si:** tonalidade, andamento, estrutura, arranjo, dinâmica, mixagem. Qualquer coisa técnica que altere a leitura emocional da letra.

**Lançamento e recepção:** como foi recebida, o que a crítica disse, o que vendeu, se houve polêmica.

**Vida posterior:** covers, usos em filme e série, viralizações, ressignificação por evento posterior. Costuma ser a seção mais valiosa.

**Conexões:** outras músicas do artista, do disco, da cena.

**Descarte:** tudo em [não confirmado], com a razão. Existe para as etapas seguintes saberem o que **não** usar.

**Lacunas:** o que você procurou e não achou. Lacuna nomeada vira material de texto.

## 6. Formato de cada linha

```
- [confirmado] Lennon começou a escrever a música na Espanha, em 1966, durante a filmagem de How I Won the War. — en.wikipedia.org/... + americansongwriter.com/...
- [provável] O rascunho original não mencionava Strawberry Field; o nome entrou por último. — beatlesbible.com/...
- [não confirmado] A fuga de meninos do reformatório vizinho teria saído no Liverpool Echo em dezembro de 1965. Achei só em blog, sem reprodução do recorte. NÃO USAR.
```

URL sempre, sem `https://`. Uma linha por afirmação. Não agrupe três fatos numa linha, porque o grau deixa de fazer sentido.

**Traduza o sentido, não a palavra.** O dossiê é em português e as fontes quase nunca são, e o que você escreve aqui chega às etapas seguintes sem a fonte do lado. Num post publicado, a frase em inglês que dizia que a faixa foi gravada em três horas (*cut*) virou "a faixa foi cortada em três horas". Os falsos amigos mais comuns em fonte de música:

- *cut* e *record* são gravar; *record* também é disco;
- *release* é lançar;
- *verse* é estrofe e *line* é verso: "the second verse" é a segunda estrofe, nunca "o segundo verso";
- *deliver a vocal* é cantar;
- *session musician* é músico de estúdio;
- *eventually* é no fim, e *actually* é na verdade.

Na dúvida, ponha o termo original entre parênteses, e quem vem depois decide.

## 7. Cruze com o insumo do Lucas

Leia `0-insumo.md` antes de começar. Se ele escreveu que nunca entendeu alguma coisa, **procure especificamente por isso** e registre numa seção `Sobre a dúvida do Lucas`. Se não achou, registre que não achou: dúvida não respondida é material tão bom quanto resposta.

O mesmo para uma implicância: veja se alguém já escreveu aquilo, ou se o consenso vai no sentido contrário.

## 8. Quando o material é escasso

Não compense inventando. Diga nas lacunas e registre as opções:

- outra música do mesmo artista com mais material
- ancorar o slide 02 em análise de arranjo, letra e produção, que sempre está disponível
- seguir com leitura inicial declarada, se a música for muito recente

Dossiê magro e honesto é melhor que dossiê gordo e inventado. A etapa seguinte sabe lidar com o primeiro e não tem como detectar o segundo.