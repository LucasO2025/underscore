# Skills do underscore

As skills que escrevem os posts do [underscore](https://www.tiktok.com/@underxcore), um perfil que interpreta músicas. Elas rodam no Claude.ai, e o resultado de cada post é o JSON que o [gerador](https://lucaso2025.github.io/underscore/) transforma em slides.

## O pipeline

A `underscore-post-generator` é a maestra: ela coleta o que eu penso da música, conduz as etapas e monta o JSON, mas não escreve nada. Cada etapa roda num subagente com contexto limpo e recebe só os arquivos de que precisa.

| Ordem | Skill | O que faz |
| --- | --- | --- |
| 0 | [underscore-post-generator](underscore-post-generator/SKILL.md) | Coleta o que eu penso da música, faz a triagem e conduz as outras etapas |
| 1 | [underscore-pesquisa](underscore-pesquisa/SKILL.md) | Monta o dossiê, com fonte e grau de confiança em cada afirmação |
| 2 | [underscore-interpretacao](underscore-interpretacao/SKILL.md) | Propõe leituras próprias, cada uma com a âncora e o que a derrubaria |
| 3 | [underscore-angulo](underscore-angulo/SKILL.md) | Escolhe a leitura e a forma do post, e decide o que fica de fora |
| 4 | [underscore-escrita](underscore-escrita/SKILL.md) | Escreve os slides lendo só o briefing do ângulo e o que eu disse |
| 5 | [underscore-auditoria](underscore-auditoria/SKILL.md) | Audita o texto às cegas, sem ver fonte nem briefing |
| 6 | [reviews-json-underscore](reviews-json-underscore/SKILL.md) | Checa fatos, datas, citações de letra e atribuições antes de publicar |
| 7 | [underscore-serie](underscore-serie/SKILL.md) | Compara o post com os 10 anteriores e barra repetição (a contagem é do `scripts/serie.py`) |

No modo manual, o fluxo para duas vezes para eu decidir: depois da triagem e depois do ângulo. No automático, ele decide sozinho. As etapas 5, 6 e 7 podem rodar juntas.

## Da resposta aos slides

No fim, a maestra cria uma issue por post no repositório, pela API do GitHub. A issue dispara a automação (`scripts/preparar_post.py`), que busca a capa, baixa a foto do slide 4, calcula a waveform pela prévia de 30 s e responde com o link do gerador já montado. Se a conversa não tiver acesso ao GitHub, a resposta termina com o link do formulário "Post pronto", e eu colo a resposta lá.

## Reviews de álbum

A [underscore-notas](underscore-notas/SKILL.md) fica fora do pipeline. Ela me entrevista para dar nota a um álbum e entrega o JSON do cartão de notas do gerador.
