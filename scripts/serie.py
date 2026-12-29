#!/usr/bin/env python3
"""Compara um post do underscore com os anteriores e aponta o que está se repetindo.

  python3 scripts/serie.py candidato.json --pasta posts --n 10
  python3 scripts/serie.py candidato.json --anteriores a.json b.json   (do mais novo ao mais antigo)
  python3 scripts/serie.py --historico --pasta posts --n 5          (forma e lente dos últimos posts, para o ângulo)

Só conta, não opina: a leitura de sentido é da skill underscore-serie.
Sai com código 1 quando alguma repetição passa do limite. Lente repetida é aviso e não muda o código.
"""
import argparse, json, re, sys, unicodedata
from pathlib import Path

NOVO = "slides"


def limpo(s):
    return re.sub(r"\s+", " ", (s or "").replace("**", "")).strip()


def sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")


def texto(p, *campos):
    return " ".join(limpo(p[NOVO].get(c)) for c in campos)


def ab(p):
    return sem_acento(texto(p, "interpretationA", "interpretationB"))


# cada marca: (nome, dono, limite nos 10 anteriores, função que diz se o post tem)
FORMULAS_GANCHO = {
    "alguém escreveu/compôs": r"\b(escreveu|compos)\b",
    "alguém gravou": r"\bgravou\b",
    "alguém contou/disse": r"\b(contou|conta|disse|diz)\b",
    "no clipe": r"\bclipe\b",
    "pergunta": r"\?\s*$",
    "começa/termina": r"\b(comeca|comecou|termina|terminou)\b",
}


def segundo_paragrafo(p):
    partes = [x for x in re.split(r"\n\n+", p[NOVO].get("interpretationA") or "") if x.strip()]
    return sem_acento(limpo(partes[1])) if len(partes) > 1 else ""


MARCAS = [
    ('"só que" nos slides 2 e 3', "escrita", 4, lambda p: bool(re.search(r"\bso que\b", ab(p)))),
    ("slide 2 vira no segundo parágrafo com só que/mas/porém", "escrita", 5,
     lambda p: bool(re.match(r"(so que|mas|porem)\b", segundo_paragrafo(p)))),
    ('"pra mim / eu ouço / me parece" nos slides 2 e 3', "escrita", 6,
     lambda p: bool(re.search(r"\b(pra mim|para mim|eu ouco|eu leio|me parece)\b", ab(p)))),
    ("leitura comum apresentada com fácil/costuma/dá para ouvir", "escrita", 4,
     lambda p: bool(re.search(r"\b(e facil ouvir|costuma ser ouvid|se costuma ouvir|da para ouvir|facil ler)", sem_acento(texto(p, "interpretationA"))))),
    ("fecho aponta para o fim da música", "escrita", 4,
     lambda p: bool(re.search(r"\b(fim|final|termina\w*|acaba\w*|ultim[ao]s?)\b", sem_acento(texto(p, "closing"))))),
    ("fecho diz que a letra não conta/responde", "escrita", 3,
     lambda p: bool(re.search(r"\b(ninguem|nenhum\w*|nao)\b.*\b(diz|conta|responde|explica)\b", sem_acento(texto(p, "closing"))))),
    ("slide 3 termina na frase em destaque", "escrita", 5,
     lambda p: (p[NOVO].get("interpretationB") or "").rstrip().endswith("**")),
]


def ngramas(t, n):
    w = re.findall(r"\w+", sem_acento(t))
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}


def comparar(cand, ant, n=10):
    ant = [p for p in ant if p.get(NOVO)][:n]
    achados, contagem, avisos = [], [], []
    escala = len(ant) / 10 if ant else 0
    for nome, dono, limite, tem in MARCAS:
        q = sum(tem(p) for p in ant)
        meu = tem(cand)
        contagem.append((nome, meu, q, len(ant)))
        if meu and ant and q >= max(2, round(limite * escala)):
            achados.append((dono, f"{nome}: este post e {q} dos {len(ant)} anteriores"))
    # gancho
    g = sem_acento(texto(cand, "hook"))
    for nome, rx in FORMULAS_GANCHO.items():
        if not re.search(rx, g):
            continue
        q = [bool(re.search(rx, sem_acento(texto(p, "hook")))) for p in ant]
        contagem.append((f"gancho: {nome}", True, sum(q), len(ant)))
        if q and (q[0] or sum(q) >= max(2, round(3 * escala))):
            quando = "o post logo antes usa a mesma" if q[0] else f"{sum(q)} dos {len(ant)} anteriores usam"
            achados.append(("escrita", f"construção do gancho ({nome}): {quando}"))
    ini = " ".join(g.split()[:2])
    for p in ant[:5]:
        if " ".join(sem_acento(texto(p, "hook")).split()[:2]) == ini:
            achados.append(("escrita", f'gancho começa igual ao de "{p.get("song")}": "{ini}"'))
    # dentro do próprio post: o gancho não pode ser o gancho do slide 4 com outras palavras
    pal = lambda t: {w for w in re.findall(r"\w{4,}", sem_acento(t))}
    a, b = pal(texto(cand, "hook")), pal((cand[NOVO].get("curiosity") or {}).get("gancho", ""))
    if b and len(a & b) >= 3 and len(a & b) / min(len(a), len(b)) >= 0.5:
        achados.append(("escrita", "o gancho do post repete o gancho do slide 4: " + ", ".join(sorted(a & b))))
    # frases inteiras reaproveitadas
    campos = ("hook", "interpretationA", "interpretationB", "closing")
    meus = ngramas(texto(cand, *campos), 6)
    for p in ant:
        comum = meus & ngramas(texto(p, *campos), 6)
        if comum:
            achados.append(("escrita", f'trecho igual ao de "{p.get("song")}": "{sorted(comum)[0]}"'))
    # forma e artista
    f = sem_acento(cand.get("forma") or "")
    if f and ant:
        formas = [sem_acento(p.get("forma") or "") for p in ant]
        if formas[0] == f:
            achados.append(("angulo", f'mesma forma do post anterior: {cand["forma"]}'))
        elif formas.count(f) >= 4:
            achados.append(("angulo", f'forma {cand["forma"]} em {formas.count(f)} dos {len(ant)} anteriores'))
    # lente: aviso, não devolução. Quem evita a repetição é o ângulo, antes de escrever.
    lt = sem_acento(cand.get("lente") or "")
    if lt and ant:
        lentes = [sem_acento(p.get("lente") or "") for p in ant]
        contagem.append((f'lente: {cand["lente"]}', True, lentes.count(lt), len(ant)))
        if lentes[0] == lt:
            avisos.append(f'mesma lente do post anterior: {cand["lente"]}')
        elif lentes[:5].count(lt) >= 3:
            avisos.append(f'lente {cand["lente"]} em {lentes[:5].count(lt)} dos 5 anteriores')
    if not cand.get("serie"):
        art = sem_acento(cand.get("artist") or "")
        for i, p in enumerate(ant[:5], 1):
            if sem_acento(p.get("artist") or "") == art:
                achados.append(("escolha", f'mesmo artista há {i} post(s) ("{p.get("song")}"), sem ser série'))
                break
    return achados, contagem, avisos


def carregar_pasta(pasta, excluir=None):
    """Posts de música da pasta posts/, do mais novo ao mais antigo (ordem do index.json)."""
    pasta, lista = Path(pasta), []
    for item in json.loads((pasta / "index.json").read_text(encoding="utf-8")):
        arq = pasta / item["nome"] / "post.json"
        if item.get("tipo") == "musica" and arq.exists():
            p = json.loads(arq.read_text(encoding="utf-8"))
            if excluir is None or (p.get("song"), p.get("artist")) != excluir:
                lista.append(p)
    return lista


def historico(posts, n):
    print(f"Últimos {min(n, len(posts))} posts (do mais novo ao mais antigo): forma · lente")
    for p in posts[:n]:
        print(f'- {p.get("song")} ({p.get("artist")}): {p.get("forma") or "sem forma"} · {p.get("lente") or "sem lente"}')
    lentes = [p.get("lente") for p in posts[:n] if p.get("lente")]
    if lentes:
        print("\nLentes:", ", ".join(f"{l} {lentes.count(l)}" for l in sorted(set(lentes), key=lambda l: -lentes.count(l))))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("candidato", nargs="?")
    ap.add_argument("--historico", action="store_true", help="só lista forma e lente dos últimos posts")
    ap.add_argument("--pasta", help="pasta posts/ do repositório, com o index.json")
    ap.add_argument("--anteriores", nargs="*", default=[], help="arquivos, do mais novo ao mais antigo")
    ap.add_argument("--n", type=int, default=10)
    a = ap.parse_args()
    ant = [json.loads(Path(x).read_text(encoding="utf-8")) for x in a.anteriores]
    if a.historico:
        historico(ant + (carregar_pasta(a.pasta) if a.pasta else []), a.n)
        return 0
    if not a.candidato:
        ap.error("informe o candidato, ou use --historico")
    cand = json.loads(Path(a.candidato).read_text(encoding="utf-8"))
    if a.pasta:
        ant += carregar_pasta(a.pasta, (cand.get("song"), cand.get("artist")))
    achados, contagem, avisos = comparar(cand, ant, a.n)
    print(f'# {cand.get("song")} — {cand.get("artist")}')
    print(f"comparado com {min(len(ant), a.n)} posts")
    print("\nRESULTADO:", "DEVOLVE" if achados else "PASSA")
    for dono, x in achados:
        print(f"- [{dono}] {x}")
    if avisos:
        print("\nAVISOS (não devolvem; registre na entrega e para a próxima escolha):")
        for x in avisos:
            print(f"- [ângulo] {x}")
    print("\nContagem (este post / anteriores):")
    for nome, meu, q, t in contagem:
        print(f'- {nome}: {"sim" if meu else "não"} / {q} de {t}')
    return 1 if achados else 0


if __name__ == "__main__":
    sys.exit(main())
