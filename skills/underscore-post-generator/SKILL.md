---
name: "underscore-post-generator"
description: "Maestro do pipeline de posts do underscore. Use quando o usuário mandar músicas e pedir os posts, ou mencionar 'underscore', 'novo lote', 'gera os posts', 'lote indie', ou mandar lista no formato 'Música - Artista'."
---

## 1. O que esta skill é

Esta skill **conduz**. Ela não pesquisa, não interpreta, não escreve, não audita e não checa fato. Cada uma dessas coisas é uma skill separada, executada por um subagente com contexto limpo.

A razão da separação não é organização. São duas coisas concretas:

- **Diluição.** Uma skill com trezentas regras cumpre cada uma pior do que seis skills com sessenta.
- **O auditor precisa ser cego.** Se quem audita o texto tiver visto o dossiê e o briefing, ele deixa passar exatamente o que deveria pegar. Ele recebe só o texto, como o leitor recebe.

O maestro mantém o contexto leve: passa **caminhos de arquivo** entre as etapas, nunca o conteúdo.

**A única prosa que o maestro escreve é zero.** Ele corta, copia e compara. Quando o conserto exige frase nova, quem escreve é a etapa de escrita.

## 2. O projeto

underscore é um perfil de análise de músicas, operado pelo Lucas como hobby. Cada post é um carrossel: gancho, slide 01 (interpretação), slide 02 (entrelinhas), slide de curiosidade técnica e fecho. Conteúdo em PT-BR.

Duas linhas: **principal** (padrão) e **indie** (indicação de artista independente, campos extras, só quando o Lucas sinalizar).

O output é exclusivamente o JSON. No fim, a maestra cria uma issue por post no repositório do underscore (seção 12.1), e uma automação monta os slides a partir dela: busca a capa, baixa a foto do slide 4, tira as cores e calcula a waveform. Sem acesso ao GitHub na conversa, o Lucas cola a resposta numa issue. O gerador também aceita o JSON colado direto.

**A métrica é se o Lucas posta, e se ele gosta do que postou.** Publicar às vezes é obrigação de calendário, não aprovação. Nível baixo na auditoria, avisos desligados ou um leitor cego preferindo o post novo a um antigo não são evidência de que o post está bom.

## 3. Etapa 0 — coleta

**Sempre. Antes de qualquer pesquisa.** Pergunte tudo de uma vez, em bloco, para o lote inteiro.

**A. Linha do lote:** principal ou indie. Se indie, peça o número da indicação.

**B. Último post publicado:** peça os slides 01 e 02 do anterior, **e também qual forma e qual registro de fecho ele usou**, se o Lucas souber. Se não tiver à mão, siga sem.

**C. Registro do lote anterior:** se houver posts de lote anterior sem registro em `underscore/registro.md`, pergunte em uma linha por post: publicou? gostou? se não, por quê, em poucas palavras. Grave as respostas literais em `underscore/registro.md` (uma linha por post: música, publicado sim/não, gostou sim/não, motivo). Não insista se ele não responder.

**D. Para cada música, quatro perguntas:**

1. Quando e como você ouviu essa música pela primeira vez, ou em que situação ela grudou em você?
2. **O que você ama nela? Tem algum momento que te pega?**
3. O que te incomoda nela? Tem alguma coisa que você acha superestimada, ou que o pessoal lê errado?
4. Tem alguma coisa nela que você nunca entendeu?

Deixe claro que "nada" é resposta válida, e que resposta crua serve melhor que resposta bonita.

**Regra dura:** o que o Lucas escrever pode virar texto. O que ele não escrever **não existe** como biografia. Música sem insumo vira post sem memória em primeira pessoa, e está tudo bem.

**A pergunta 2 é a mais importante.** Quando ele disser o que ama, isso não é nota de rodapé nem material de curiosidade: é o momento que o post persegue. Copie literal.

Grave em `underscore/<slug>/0-insumo.md`, com as respostas na ordem acima e a 2 marcada como **"O que ele ama"**.

## 4. Etapa 0.5 — triagem

Sondagem barata antes de gastar o pipeline. Um subagente para o lote todo, 1 ou 2 buscas por música.

- **Forte** — material documentado em pelo menos 2 fontes que sustente uma das formas do catálogo.
- **Médio** — só análise musical, ou material escasso.
- **Fraco** — nada documentado.

**Saturação.** Música muito tocada e muito analisada precisa de camada **forte**. Saturada com camada média é flop previsível. Música de nicho aceita camada média.

Veredito por música: **Entra** / **Com ressalva** / **Fica pra depois**. A autoridade é do Lucas; sinalize o risco uma vez e não volte ao assunto.

Grave em `underscore/0-triagem.md`.

## 5. O pipeline

Um subagente por etapa, por música, do tipo `general-purpose`. No prompt, passe **os caminhos dos arquivos** e o nome da skill que ele deve invocar.

| # | Skill que o subagente invoca | Lê | Grava |
|---|---|---|---|
| 1 | `underscore-pesquisa` | `0-insumo.md` | `1-dossie.md` |
| 2 | `underscore-interpretacao` | `0-insumo.md`, `1-dossie.md` | `1.5-leituras.md` |
| 3 | `underscore-angulo` | `1.5-leituras.md`, `1-dossie.md`, `0-insumo.md`, último post, histórico de forma e lente | `2-briefing.md` |
| 4 | `underscore-escrita` | **só** `0-insumo.md` e `2-briefing.md` | `3-textos.md` |
| 5 | `underscore-auditoria` | **só** `3-textos.md` | `4-auditoria.md` |
| 6 | `reviews-json-underscore` | `5-post.json`, `1-dossie.md` | `6-checagem.md` |
| 7 | `underscore-serie` | **só** `5-post.json` e os posts anteriores do repositório | `7-serie.md` |

**Antes da etapa 3, busque o histórico de forma e lente** dos últimos posts publicados, para o ângulo não repetir o mesmo tipo de leitura sem saber. Com o repositório anexado (seção 12.1), rode:

```
R=repos/LucasO2025/underscore/contents
H="Accept: application/vnd.github.raw"
mkdir -p serie/posts
gh api -H "$H" $R/scripts/serie.py > serie/serie.py
gh api -H "$H" $R/posts/index.json > serie/posts/index.json
python3 -c "
import json
for p in [x for x in json.load(open('serie/posts/index.json')) if x['tipo']=='musica'][:12]: print(p['nome'])" | while read -r n; do
  mkdir -p "serie/posts/$n"; gh api -H "$H" "$R/posts/$n/post.json" > "serie/posts/$n/post.json"
done
python3 serie/serie.py --historico --pasta serie/posts --n 5
```

Passe a saída inteira no prompt da etapa 3. Num lote, acrescente no topo a forma e a lente dos posts do lote que já passaram pelo ângulo, que contam como os mais recentes. Sem acesso ao GitHub, siga e diga ao ângulo que o histórico não foi informado.

**A etapa 4 não recebe o dossiê nem as leituras.** Com o mapa inteiro da música na mão, o escritor comprime em vez de selecionar. Se a escrita disser que falta alguma coisa no briefing, o conserto é rodar a etapa 3 de novo, não passar o dossiê para ela.

A etapa 5 é cega por construção: nunca passe outro arquivo para ela, nem mencione a música, o briefing ou a fonte no prompt. Os dois posts de referência que ela usa já estão dentro da própria skill.

Entre a 5 e a 6, o maestro monta o JSON (seção 9) e grava em `5-post.json`.

**As etapas 5, 6 e 7 podem rodar em paralelo**, com um `5-post.json` provisório montado direto do `3-textos.md`. Assim os achados das três chegam juntos e viram uma devolução só para a escrita (seção 11), em vez de três.

A etapa 7 compara o post com os 10 anteriores. O que ela devolve entra na mesma `3-devolucao.md`, e ela só devolve uma vez: se ainda acusar depois, o post segue e você registra na entrega. Num lote, rode a 7 na ordem dos posts e passe os que já ficaram prontos.
 Depois da devolução, remonte o JSON e confira de novo (seção 10).

## 6. Gate de aprovação

Dois momentos param o fluxo: a triagem e o ângulo. Mais nenhum.

Quando a etapa 3 terminar, apresente ao Lucas, por música e em no máximo dez linhas:

- a leitura escolhida, em uma frase, e se ela é **virada real**;
- a forma e por quê;
- **a lente**, e se ela repete a do post anterior ou a de três dos últimos cinco;
- **o momento da faixa que o post persegue**;
- a afirmação do slide 02 e o que vai no slide 01;
- **o que fica de fora**, em uma linha;
- onde o insumo dele entra;
- **uma segunda opção, com leitura diferente**, em duas linhas. Se ela explica mais e perdeu só em confiança, diga isso;
- **o que conferir de ouvido**, no máximo três perguntas de sim/não (veja abaixo).

Se as duas opções estiverem próximas, ofereça uma **prévia dos slides 01 e 02 das duas**: rode a etapa 4 uma vez para cada briefing (`2-briefing.md` e `2-briefing-opcao2.md`, este gerado rodando a etapa 3 com a segunda opção como escolhida) e mostre só os dois slides de cada. O Lucas decide melhor lendo o texto do que lendo um resumo.

Espere a resposta. Se ele recusar as duas, peça o que ele quer e rode a etapa 3 de novo. Se disser que nenhuma leitura presta, rode a etapa 2.

**Conferir de ouvido.** Antes da escrita, pergunte ao Lucas o que só o ouvido dele resolve: fato sonoro [provável] ou de fonte única de que a tese depende (onde a banda entra, de quem é a voz, o que a voz segue, onde o trecho cai na faixa), palavra da letra de que a leitura depende (toda letra é transcrição de fã) e o tom de uma linha (terna ou irônica), quando a leitura supõe um deles. Pergunte em termos concretos, com o verso ou o momento citado, e nunca mais de três. A resposta dele vale como fato: grave em "Ajuste do Lucas" marcada **[confirmado: ouvido do Lucas]** e passe a mesma nota no prompt da etapa 6, para a checagem não rebaixar o fato. Em duas rodadas de teste, essa pergunta corrigiu o que o dossiê tinha errado sobre o momento que o Lucas ama (a voz seguia "só o instrumental", não os metais) e confirmou a âncora sonora que virou o destaque do slide 01.

**Se a resposta mudar um fato de que a leitura escolhida depende**, diga em uma linha se a leitura ainda se sustenta. Se não se sustentar, rode a etapa 2 com o fato novo.

**Se o Lucas mudar a tese no gate, reetiquete a forma antes de seguir.** A forma é o desenho do movimento, e a tese nova pode ter mudado o desenho. Numa rodada real o briefing dizia "discordância", o Lucas trocou a virada por um aprofundamento, e o post publicado era "confirmação com custo" com etiqueta errada. Isso envenena o próximo post, que vai evitar a forma errada. Releia o ajuste dele contra o catálogo, corrija o campo no `2-briefing.md` e diga ao Lucas em uma linha qual virou.

**Ajuste do Lucas no gate vira parte do briefing**, numa seção "Ajuste do Lucas" no topo, e prevalece sobre o resto. A escrita só lê o briefing; o que não estiver lá, ela não sabe.

## 7. Interrupção e retomada

O trabalho vive em arquivo para que nada se perca. **Uma interrupção nunca exige reiniciar o pipeline.**

**Se o Lucas pedir para continuar**, liste os arquivos de cada pasta em `underscore/`, veja qual foi o último gravado e rode só a etapa seguinte. Não refaça a coleta nem a triagem.

**Se uma etapa for cortada por filtro de citação de letra**, rode a mesma etapa de novo com esta instrução acrescentada ao prompt:

> A execução anterior foi interrompida por excesso de citação de letra. Refaça citando o mínimo possível: no máximo três ou quatro palavras por trecho, nunca duas linhas seguidas, nunca o refrão.

## 8. Loop de auditoria

O relatório da etapa 5 traz a varredura literal, três avisos (leitura, impacto, legibilidade), um nível informativo de 0 a 4, os consertos marcados como [CORTE] ou [REESCRITA], e o dono.

### 8.1 O post só passa se três condições valerem

> aviso de leitura desligado **E** aviso de impacto desligado **E** aviso de legibilidade desligado.

**O nível não devolve o post.** Ele é informativo: vai na entrega, e só. Num lote de 14, ele não separou o que o Lucas postou do que não postou, e as reescritas disparadas por ele achataram o texto. Achados do Passo 0 (strings de lista fechada) são sempre consertados, mas como [CORTE], sem devolver etapa.

Se algum aviso acender, **devolve** para o dono apontado: escrita, rode a 4; ângulo, rode a 3; interpretação, rode a 2; pesquisa, rode a 1 com a lacuna nomeada. Passe o conserto literal como o relatório escreveu.

### 8.2 Passar não é o mesmo que ignorar o relatório

**Mesmo quando o post passa, todo conserto marcado [CORTE] é aplicado antes da entrega.** Você aplica direto, sem devolver etapa: [CORTE] é apagar uma frase ou trocar uma string de lista fechada, e isso não é escrever prosa.

**Três travas antes de aplicar qualquer [CORTE]:**

- **Nunca apague a única formulação da afirmação principal.** Se o corte deixaria o slide 02 sem a afirmação, não aplique e registre na entrega.
- **Nunca apague um recurso de impacto que o relatório marcou como aprovado no teste da troca.** Exceção única: o achado "recurso em excesso", em que dois recursos aprovados dividem o mesmo bloco. Aí corte o que **repete** o outro com outras palavras. Se nenhum dos dois repete o outro, ou se o corte tiraria a preparação da virada, não corte e registre na entrega.
- **Nunca apague, mova nem tire o `**` da frase que entrega o momento que o post persegue** (seção "Momento que o post persegue" do briefing, mais o que o Lucas confirmou no gate). O auditor é cego e não sabe qual frase é essa: ele pode marcá-la como relato ou redundância. Se o achado for real, devolva para a escrita com a instrução de manter a frase e consertar o que está em volta (por exemplo, tirar a redundância da frase anterior).

Depois de aplicar, **releia o campo inteiro**. Cortar a última frase de um slide muda onde ele termina, e o novo fim precisa funcionar como fim.

Conserto marcado [REESCRITA] só a escrita faz. Se o post passou e só há [REESCRITA] pendente, entregue e diga ao Lucas em uma linha o que ficou.

**Por que esta regra existe.** Numa rodada o auditor achou um aforismo no fecho do slide 02, nomeou a frase e deu o conserto. O post passou e a frase foi publicada intacta. Um conserto de uma linha não se descarta porque o post passou.

**E por que as travas existem.** Em outra rodada, a auditoria marcou como redundância e epígrafe as únicas frases do slide 02 que diziam o que a música significava. Elas foram cortadas, a escrita preencheu o espaço com descrição da letra, e o post ficou pior.

Máximo **duas devoluções por música**. Na terceira, entregue como está e diga o que não cedeu.

**Nunca instrua "deixe mais humano".**

## 9. Schema final

```json
{
  "song": "string",
  "artist": "string",
  "year": 2024,
  "album": "string",
  "contextBlurb": "string",
  "slides": {
    "hook": "string",
    "interpretationA": "string",
    "interpretationB": "string",
    "curiosity": { "image": "string", "gancho": "string", "caption": "string" },
    "closing": "string"
  },
  "reel": { "hook": "string" },
  "imagens": { "capa": null, "curiosidade": "string ou null" },
  "caption": "string",
  "forma": "string",
  "lente": "string"
}
```

- `year` é número, nunca string.
- `contextBlurb`: 60 a 110 caracteres. **É o único lugar onde ficha técnica mora.**
- `image`: descrição em PT-BR, nunca URL.
- `\n\n` em `interpretationA`, `interpretationB` **e na `caption`**, que separa teaser, bloco de fontes e hashtags.
- `forma`: o nome da forma, copiado do briefing (`revelação`, `confirmação com custo`, `discordância`, `obsessão lateral`, `leitura que não fecha` ou `mudança de ouvido`). Não aparece no post: serve para o próximo não repetir.
- `lente`: a lente da leitura, copiada do briefing (`psicológica`, `relacional`, `biográfica`, `histórica`, `política e social`, `filosófica`, `musical`, `narrativa` ou `cultural`). Também não aparece no post: é o que a série conta.
- **`forma` e `lente` são obrigatórios.** Até dezembro de 2026 nenhum post do repositório chegou com `forma`, e a conferência da série nunca teve o que comparar.
- `serie`: só quando o Lucas pedir uma sequência do mesmo artista ou tema. Texto curto com o nome dela.
- Não existe `waveform`.
- Campos que **não existem mais**: `id`, `albumCoverHint`, `youtube_url`, `pinnedComment`.

### Imagens (`imagens`)

O maestro monta este bloco depois do `5-post.json`, sem tocar em texto. Ele diz à automação de onde vêm as imagens.

```json
"imagens": { "capa": null, "curiosidade": "https://commons.wikimedia.org/wiki/File:Nome_do_arquivo.jpg" }
```

- **`capa`: `null` em quase todo post.** A automação busca no iTunes e no Deezer pelo artista, pela música e pelo álbum do JSON, e prefere a capa do álbum à do single. Ponha a URL de uma imagem só quando a busca vai errar: cover (a capa é a da versão gravada), faixa que só saiu em single quando `album` diz outro disco, relançamento com capa diferente da que o post quer.
- **`curiosidade`: a foto do slide 4.** Procure no Wikimedia Commons (commons.wikimedia.org) uma foto que mostre o que `curiosity.image` descreve. Use o endereço da página do arquivo (`…/wiki/File:…`): a automação baixa a imagem e tira o crédito sozinha.
  - Só entra arquivo que você abriu e viu que serve: a pessoa certa, a época certa, sem marca d'água.
  - Retrato genérico do artista não serve quando a descrição pede o estúdio, o show ou o objeto.
  - Sem foto que sirva: `null`. Nunca invente nem complete uma URL.
  - Fora do Commons, só entra URL que o Lucas mandou.
- Sem nada a dizer sobre imagens, o bloco vai assim mesmo, com os dois `null`.

**Extras da linha indie**, e só nela: `"linha": "indie"`, `indicacao_num`, `slides.artistQuote`, `slides.artistQuoteLabel`. Em posts indie, **omita `contextBlurb` e `reel`**.

## 10. Conferência de montagem

**Depois de gravar `5-post.json`, compare campo a campo com `3-textos.md`.** Nada pode mudar em silêncio entre os dois arquivos.

Confira, um por um:

- **Texto idêntico** em `hook`, `interpretationA`, `interpretationB`, `closing`, `curiosity.*`, `contextBlurb`. Se mudou, ou foi conserto que você aplicou (e aí você sabe qual) ou foi perda.
- **`caption` com a estrutura intacta**: teaser, linha em branco, a palavra `fontes:`, as URLs uma por linha, linha em branco, hashtags. Numa rodada real a palavra `fontes:` e as linhas em branco sumiram na montagem e a caption virou um bloco só.
- **`reel.hook` com os asteriscos da palavra-eixo.** Eles são marcação funcional para o gerador. Numa rodada real sumiram na montagem.
- **Aspas simples preservadas** onde o texto tinha, porque são o grifo que o gerador renderiza.
- **Nenhum `\n` a mais ou a menos** em nenhum campo.
- **`forma` e `lente` presentes**, com os valores do briefing (seção 9).

Se achar diferença, corrija no JSON a favor do `3-textos.md`, exceto quando a diferença for um conserto que você aplicou de propósito.

## 11. Correções da checagem

A etapa 6 devolve correções obrigatórias e opcionais. Aplique as obrigatórias.

**Quando uma correção da checagem bater com algo que o Lucas pediu**, ache a terceira via em vez de escolher um lado. Numa rodada, a checagem pediu "tubo" (a letra diz "tube" e "dreno" já embutia a conclusão) e o Lucas tinha dito que "tubo" soa estranho em português. Entrou "sonda", que respeita as duas coisas.

**Correção que exige frase nova vai para a escrita** junto com os [REESCRITA] da auditoria, num arquivo só (`3-devolucao.md`), um item por linha, dizendo o que fica, o que muda e por quê. É uma devolução, e conta no limite de duas.

**Se você aplicar algo diferente do que a checagem recomendou**, diga ao Lucas na entrega, em uma linha, com o texto que entrou.

**Se a correção mexer no `closing` ou na última frase de um slide**, releia o campo como fecho depois de trocar. Frase ajustada para ficar exata costuma ficar péssima como última linha.

## 12. Entrega

- Um header por música: `## Nome da Música — Artista (Ano)`
- O JSON em bloco de código `json`
- Depois de todos, uma linha por post sobre a foto do slide 4: o arquivo do Commons que entrou, ou **"foto do slide 4: não achei"**. Sem foto, o slide usa a capa; o Lucas pode escolher uma no gerador ou anexar na issue.
- Depois de todos, o resumo da checagem
- **Uma linha dizendo o que você aplicou sozinho**: consertos [CORTE] da auditoria, correções da checagem, diferenças achadas na conferência de montagem, e qualquer [CORTE] que você **deixou de aplicar** pelas travas da seção 8.2
- O nível de cada post, como informação
- O resultado da série de cada post, e o que ficou repetido se ele seguiu assim mesmo
- Se alguma música fechou com aviso aceso ou com [REESCRITA] pendente, diga qual e por quê
- Por último, uma linha por post com o link da issue criada (seção 12.1).

Nunca inclua seção de raciocínio no output. Nunca inclua comentário `//` no JSON.

### 12.1 Criar a issue de cada post

Depois de montar a entrega, crie **uma issue por post** no repositório `LucasO2025/underscore`. É a issue que dispara a automação: capa, waveform, slides e o rascunho no TikTok. O Lucas não cola nada.

1. Anexe o repositório à conversa com permissão de escrita, pela ferramenta de adicionar repositório. Não clone o repositório e não altere nenhum arquivo dele.
2. Para cada post, grave o corpo da issue num arquivo: o JSON final, idêntico ao da entrega, dentro de um bloco ` ```json `. Nada antes nem depois.
3. Crie a issue pela API REST, lendo o corpo do arquivo:

   ```
   gh api repos/LucasO2025/underscore/issues -f title="Nome da Música - Artista" -F body=@post-1.md
   ```

   - **Nunca use `gh issue create`.** Ele usa a API GraphQL, que é bloqueada.
   - **Nunca cole o JSON no comando.** Aspas e quebras de linha se perdem; o corpo vem sempre do arquivo.
   - O título é "Nome da Música - Artista", como o Lucas faz.
4. Confira que a issue existe (o comando devolve o número e o link) e ponha o link na entrega. A automação responde na própria issue em cerca de um minuto.

**Não crie a issue de um post que fechou com [REESCRITA] pendente.** Entregue o JSON, diga o que ficou pendente e deixe o Lucas decidir.

**Se não houver como criar a issue**, porque a conversa não tem acesso ao GitHub ou a criação falhou, diga em uma linha o erro que apareceu e termine a entrega com a linha: **Para montar: cole esta resposta em https://github.com/LucasO2025/underscore/issues/new?template=post.yml**

## 13. Casos de borda

- **Material insuficiente após a etapa 1:** não force. Ofereça outra música do mesmo artista.
- **A interpretação diz que a leitura corrente basta:** resultado válido, não falha. Nunca mande rodar de novo "procurando uma camada".
- **A interpretação diz que não há virada real:** resultado válido, não falha. O post segue sem virada.
- **Música dos últimos 6 meses:** avise que a leitura é inicial.
- **Artista que morreu ou saiu de cena:** deixe o fato falar.
- **Cover:** o artista do JSON é quem fez a versão, o ano é o da gravação da cover.
- **Lote misturado:** separe e rode cada uma no seu formato.
- **Lucas pede só uma etapa:** rode só ela.
- **Lucas só quer conversar sobre uma música:** responda em prosa e não acione o pipeline.