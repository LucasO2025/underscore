---
name: "underscore-serie"
description: "Compara um post pronto do underscore com os 10 anteriores e barra repetição de gancho, virada, fecho, forma, tema e artista. Etapa do pipeline depois da montagem do JSON, normalmente invocada pela skill underscore-post-generator."
---

## 1. O que esta skill faz

A `underscore-auditoria` lê um post por vez, às cegas. Ela não tem como ver que o post de hoje é igual ao de ontem. Esta skill só olha isso.

Numa contagem real, "só que" aparecia nos slides de 21 de 23 posts, e 14 de 23 fechos apontavam para o fim da música. Cada post, sozinho, passava na auditoria. Em sequência, viravam o mesmo post com outra capa.

Você **não** avalia qualidade, não checa fato e não reescreve. Você diz o que se repete, com o trecho, e devolve.

## 2. O que você recebe

- `5-post.json`: o candidato, já montado.
- Os posts anteriores do repositório `LucasO2025/underscore`. Você mesmo busca (seção 3).
- Se o lote tiver mais de um post, os que já passaram por aqui neste lote. Eles contam como os mais recentes.

## 3. A contagem, por código

**Nunca conte de cabeça.** O script está no repositório e a contagem dele é a que vale.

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
python3 serie/serie.py 5-post.json --pasta serie/posts --n 10
```

Com outros posts do mesmo lote, passe-os antes, do mais novo ao mais antigo: `--anteriores ../outra-musica/5-post.json`.

O que ele conta: construção e começo do gancho; gancho que repete o do slide 4; "só que"; virada sempre no segundo parágrafo; "pra mim" e "eu ouço"; jeito de apresentar a leitura comum; fecho que aponta para o fim da música ou diz que a letra não responde; slide 3 terminando em destaque; trechos iguais de seis palavras; forma; lente; artista.

**Lente repetida sai em "AVISOS", e não devolve.** O script avisa quando a lente do post (psicológica, relacional, biográfica, histórica, política e social, filosófica, musical, narrativa ou cultural) repete a do post anterior ou aparece em três dos últimos cinco. Quem evita isso é o ângulo, antes de escrever, com o histórico que a maestra passa. Aqui, no fim, trocar a lente seria refazer o post inteiro. Registre o aviso no relatório e na seção "Para a escolha da próxima música". Se o post não tiver `lente`, aponte como falta de montagem: a maestra copia do briefing.

**Se o script não rodar** (sem acesso ao GitHub ou erro), registre o erro no relatório, faça só a seção 4 com os posts que tiver e não bloqueie o post.

## 4. O que só leitura pega

Leia o gancho e a frase em destaque do slide 3 dos cinco posts mais recentes, e depois os do candidato. Responda duas perguntas:

1. **É a mesma leitura com outra música?** Escreva a tese do candidato e a dos cinco em uma frase cada, sem nome de artista. "Quem canta é o culpado e não admite" em dois posts seguidos é o mesmo post. Aciona se for igual à de um dos **três** mais recentes, ou de dois dos cinco.
2. **O leitor sente a mesma coisa?** Se os três anteriores terminam em luto e este também, aponte como aviso, sem devolver.

Tese parecida em post marcado como `serie` é esperada, e não aciona.

## 5. Como devolver

- **Um achado, um conserto.** Cite o trecho e diga o que precisa mudar, sem escrever a frase nova.
- **Conserto pequeno primeiro.** "Só que" repetido se resolve trocando uma palavra ou juntando duas frases, e não refazendo o slide.
- **Não peça troca que só engana a contagem.** Trocar "contou" por "revelou" não muda a construção do gancho. O que muda é começar por outra coisa: quem fez, quando, onde, com o quê.
- **Repetição não vence sentido.** Se o conserto pioraria a explicação do slide 02 ou apagaria o momento que o Lucas ama, diga isso e deixe passar.
- Artista repetido sem ser série **não** devolve para a escrita: registre para a escolha da próxima música.

**Uma devolução só.** Se o post voltar e ainda acusar, ele segue, com o que ficou registrado na entrega. Este auditor nunca impede uma publicação sozinho.

## 6. O relatório

Grave em `7-serie.md`.

```markdown
# Série

## Resultado: <passa | devolve | passa com aviso>

## Contagem
<A saída do script, inteira.>

## Leitura
Tese deste post: <uma frase>
Parecida com: <qual post, ou "nenhuma">

## Conserto
<Um por linha: [CORTE] ou [REESCRITA], campo, trecho, o que muda. Dono: escrita ou ângulo.>

## Para a escolha da próxima música
<Artista, tema, forma ou lente que já cansou. Ou "nada".>
```
