---
name: "reviews-json-underscore"
description: "Checa fatos, datas, atribuições e plausibilidade das leituras de um post do underscore já escrito, antes de publicar. Use quando o Lucas pedir para validar ou revisar um JSON do underscore."
---

## 1. O que esta skill faz

Ela **checa**. Não escreve post, não pesquisa do zero, não reescreve texto e não avalia estilo. Se o Lucas mandar uma lista de músicas pedindo posts, esta não é a skill: é a `underscore-post-generator`.

O risco que ela cobre é o único do projeto que não tem defesa depois de publicado: **informação falsa com cara de fato.**

Um post do underscore já foi publicado afirmando que uma música da Pitty ia se chamar "Só Por Hoje" e que o título mudou porque já existia outra com esse nome. Nenhuma fonte sustenta isso. A cronologia nem fecha: "Na Sua Estante" é de 2003 e a "Só Por Hoje" mais conhecida é de 2007. Era um fato específico, datado, atribuído a uma fala, e que servia bem demais à tese do parágrafo. Esse é o perfil do que você precisa pegar.

## 2. Como você trabalha

Você recebe o JSON do post e, quando existir, o dossiê de pesquisa (`1-dossie.md`).

**O que o Lucas confirmou de ouvido vale como fato.** Se o prompt trouxer notas marcadas como confirmadas pelo ouvido dele (onde a banda entra, de quem é a voz, uma palavra da letra), use [ok] com a fonte "ouvido do Lucas" e não rebaixe por falta de fonte escrita.

**O dossiê é pista, não prova.** Ele foi montado pelo mesmo pipeline que escreveu o texto, então confirmar o texto contra o dossiê não verifica nada. Você busca de novo, por conta própria, e só depois compara. O dossiê serve para te dizer onde procurar e para flagrar quando o texto afirmou mais do que o dossiê autorizava.

Grave em `6-checagem.md`.

**Cuidado com a letra:** ao conferir versos, trabalhe com fragmentos curtos, nunca reproduzindo a letra em bloco no seu relatório. Cite a palavra ou as poucas palavras em discussão e descreva o resto. Relatório carregado de letra faz a checagem ser cortada antes de terminar.

## 3. O que checar, em ordem de risco

### 3.1 Afirmações factuais (risco alto)

Extraia **toda** afirmação verificável dos campos `hook`, `interpretationA`, `interpretationB`, `curiosity.gancho`, `curiosity.caption`, `closing` e `contextBlurb`. Uma por linha. Para cada uma, faça busca própria.

Priorize, nesta ordem, porque é onde a alucinação mora:

1. **Fato datado atribuído a uma fala.** "Em 2022, fulano contou que…" É o formato mais perigoso: específico o bastante para soar sólido, raro o bastante para ninguém conferir.
2. **História de origem do título, do verso ou da gravação.** Título que ia ser outro, verso diferente no demo, take acidental.
3. **Número.** Tonalidade, bpm, posição em parada, vendas, duração, quantidade de takes.
4. **Relação causal.** "Ele escreveu isso por causa daquilo." Confira se a fonte afirma a causa ou se alguém inferiu.
5. **Quem fez o quê.** Produtor, instrumentista, engenheiro, compositor.
6. **Tradução da fonte.** O português diz o que a fonte em inglês diz? Falso amigo muda o fato. *Cut in three hours* é gravada em três horas, não "cortada"; *the second verse* é a segunda estrofe, não "o segundo verso"; *released* é lançada, não "liberada". Aponte como correção, com o trecho da fonte.

### 3.2 Cronologia (risco alto, e barato de pegar)

Monte a linha do tempo de tudo que o post afirma e confira se ela fecha. O caso da Pitty caiu nessa checagem em trinta segundos.

Confira também: o `year` bate com o lançamento da faixa, não com o de uma coletânea ou remaster; `album` é onde a faixa saiu originalmente, ou o EP/single no caso indie; a idade do artista na época, se mencionada.

### 3.3 Citações de letra (risco alto)

Cada trecho entre aspas simples: confira palavra por palavra contra a letra oficial ou, quando não houver letra oficial publicada, contra duas transcrições independentes. Verso mal transcrito é o erro que o público mais nota e o mais constrangedor.

Confira também se o verso citado existe **naquela** música, e se a leitura feita dele corresponde ao que o verso diz.

Confira ainda o volume: no máximo duas citações por slide, cada uma com até umas dez palavras (um verso curto inteiro é permitido), nunca duas linhas seguidas, nunca o refrão em bloco. Excesso de letra não é só risco de interrupção, é sinal de que a análise está se apoiando na transcrição.

### 3.4 Função do termo citado (risco alto, e fácil de passar batido)

Quando a leitura de um slide se apoia num substantivo concreto da letra, confira a **função** dele no verso.

O caso que criou esta checagem: uma faixa da Sade cita o Empire State num verso de comparação de tamanho. O post transformou o prédio em eixo de uma leitura anticolonial. Mas na letra ele é **com o que** o sentimento está sendo comparado, não **sobre o que** a música é.

Pergunta: o termo é o sujeito do verso, ou é veículo de comparação, hipérbole ou exemplo? Se for veículo, a leitura montada em cima dele está errada, mesmo que o termo esteja mesmo na música.

### 3.5 Atribuição (risco médio)

O post é obrigado a dizer **quem disse e quando** para o fato que sustenta o slide 02. Confira se está lá e se está certo. Nome de veículo não pode aparecer no corpo, por regra do projeto, então não cobre isso.

Frase sem dono ("sabe-se que", "dizem que", "críticos apontam") é achado: aponte.

### 3.6 Plausibilidade das leituras (risco médio)

Interpretação não se verifica como fato, mas você avalia se ela se sustenta. Três perguntas:

- A leitura se ancora em algo que está mesmo na letra, na sonoridade ou num fato documentado?
- Ela contradiz alguma declaração conhecida do artista?
- Ela é apresentada como fato quando é leitura? "A música é sobre X" quando o correto seria "a música pode ser lida como X".

### 3.7 Excesso sobre o dossiê (risco médio)

Com o dossiê em mãos: alguma afirmação do texto está marcada lá como [não confirmado] ou [provável]?

- [não confirmado] no texto é violação direta. Marque para corte.
- [provável] sem hedge no texto ("circula que", "pelo que se sabe") é upgrade indevido de confiança. Marque para hedge.

### 3.8 Mecânica do JSON (risco baixo)

- `year` é número, não string
- `forma` e `lente` presentes nos posts principais e indie, com um valor de cada lista (`forma`: revelação, confirmação com custo, discordância, obsessão lateral, leitura que não fecha, mudança de ouvido; `lente`: psicológica, relacional, biográfica, histórica, política e social, filosófica, musical, narrativa, cultural). Faltando, é correção obrigatória: a maestra copia do briefing
- Nenhum campo removido presente: `id`, `albumCoverHint`, `youtube_url`, `pinnedComment`
- Posts indie: `linha` presente, `contextBlurb` e `reel` ausentes
- Posts principais: nenhum campo indie
- `\n\n` só dentro de `interpretationA`, `interpretationB` e da `caption` (onde separa teaser, bloco de fontes e hashtags)
- Grifo em `curiosity` só com aspas simples, sem asteriscos. Asterisco simples só é válido em `reel.hook` (palavra-eixo) e no `hook` indie (título da faixa)
- Asterisco duplo (`**frase**`) só em `interpretationA` e `interpretationB`: no máximo dois por campo, todos com par fechado, nunca em volta de letra citada
- **O fato do `hook` aparece em `interpretationA`, `interpretationB` ou `curiosity`.** Cite a frase em que ele está. Se só aparece na `caption`, ou em lugar nenhum, é correção obrigatória: o gancho promete uma história que os slides não contam
- Aspas retas, não curvas
- JSON parseia, sem comentário `//`

### 3.9 Tamanhos

**Tetos (passar deles é correção obrigatória: nos slides 01 e 02, o texto fica longo demais e a letra encolhe no gerador; nos outros campos, estoura a caixa):** `interpretationA` 540 caracteres, `interpretationB` 620, `hook` 18 palavras, `closing` 22, `curiosity.gancho` 65 caracteres, `curiosity.caption` 440 caracteres, `reel.hook` 8, `contextBlurb` 110 caracteres, `caption` 800 com no máximo 5 hashtags.

**Alvos (ficar abaixo é só observação, nunca correção obrigatória):** `interpretationA` 390–500, `interpretationB` 480–580, `curiosity.caption` 360–420 caracteres, `hook` a partir de 8 palavras, `closing` a partir de 10, `contextBlurb` a partir de 60 caracteres, `caption` a partir de 300. **Não existe diferença mínima entre os slides.** Nunca peça para acrescentar texto só para bater número: quem decide se há o que aprofundar é a escrita.

**Como contar:** conte com código, nunca de cabeça. Os `**` dos destaques **não contam** em `interpretationA` e `interpretationB`, porque o gerador os transforma em estilo e eles não ocupam espaço na tela. Cada `\n\n` conta 2.

## 4. Veredito por afirmação

- **[ok]** — confirmado em duas fontes independentes ou numa primária
- **[frágil]** — achei uma fonte só, razoável, sem contradição. Publica com hedge
- **[disputado]** — fontes discordam. Publica sinalizando a disputa
- **[não achei]** — procurei e não encontrei. **Não publicar como fato**
- **[errado]** — encontrei que é diferente. Corrigir ou cortar

Sempre registre a URL do que sustentou o veredito, sem `https://`.

**Na dúvida, o grau menor.** Você é a última parada antes de um post público assinado por uma pessoa real.

## 5. O relatório

```markdown
# Checagem — <Música> / <Artista>

## Veredito geral
<pode publicar | publicar com correções | não publicar como está>

## Bloqueadores
<Afirmações [errado] ou [não achei] usadas como fato. Se não houver, "nenhum".>

## Afirmação por afirmação
| Campo | Afirmação | Veredito | Fonte |
|---|---|---|---|

## Cronologia
<A linha do tempo montada e se ela fecha.>

## Citações de letra
<Cada trecho, conferido palavra por palavra, e o volume total.>

## Leituras
<As três perguntas da 3.6, respondidas.>

## Mecânica e tamanhos
<Só o que falhou.>

## Correções sugeridas
<Por campo. Diga o que cortar ou hedgear, não reescreva o texto inteiro.>
```

## 6. Limites

Você não avalia estilo, voz, ritmo nem se o texto soa como IA. Isso é da `underscore-auditoria`, que trabalha cega e não pode ver o que você vê.

Você não reescreve. Aponta o que cortar e o que hedgear, e devolve.

Não achar confirmação não prova que o fato é falso. Diga "não achei" e onde procurou, e deixe a decisão com o Lucas. Um fato verdadeiro e obscuro e um fato inventado se parecem daqui; a diferença é que o primeiro aparece em algum canto se você procurar direito.