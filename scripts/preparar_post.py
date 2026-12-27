#!/usr/bin/env python3
"""
underscore — prepara posts para o gerador.

Roda no GitHub Actions quando o Lucas abre (ou edita) uma issue com a
resposta do Claude (ver .github/workflows/preparar-post.yml). Acha os JSONs
no texto, busca a capa (iTunes, depois Deezer), baixa a foto do slide 4
quando o JSON traz o link dela (ou quando ela vem anexada à issue), calcula
a waveform a partir da prévia de 30 s e grava tudo em posts/<nome>/. O
gerador abre com ?post=<nome> e monta os slides sozinho.

Uso:
    python3 scripts/preparar_post.py --evento <evento.json> <comentario.md>
    python3 scripts/preparar_post.py --texto <arquivo.txt> <comentario.md>
    python3 scripts/preparar_post.py --indice    (refaz posts/index.json das pastas)

Só usa a biblioteca padrão e o ffmpeg (para a waveform; sem ffmpeg o post
sai sem ela e o gerador usa a de sempre).
"""
import array
import datetime
import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
import urllib.parse
import urllib.request
import wave
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
POSTS = RAIZ / "posts"
SITE = "https://lucaso2025.github.io/underscore/"
UA = "underscore-preparo/1.0 (+https://github.com/LucasO2025/underscore)"
LIMITE = 15 * 1024 * 1024  # nenhum download passa disso
WAVEFORM_N = 56  # os mesmos 56 picos do server.py
EXTENSOES = {"image/jpeg": ".jpg", "image/jpg": ".jpg", "image/png": ".png", "image/webp": ".webp", "image/gif": ".gif"}


# ----------------------------------------------------------------------------
# rede


def baixar(url, limite=LIMITE):
    """Baixa uma URL e devolve (bytes, content-type). Erra se passar do limite."""
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        tipo = (r.headers.get("Content-Type") or "").split(";")[0].strip().lower()
        dados = r.read(limite + 1)
    if len(dados) > limite:
        raise ValueError("arquivo grande demais")
    return dados, tipo


def json_de(url):
    return json.loads(baixar(url, 4 * 1024 * 1024)[0].decode("utf-8"))


# ----------------------------------------------------------------------------
# texto da issue: os JSONs e as imagens anexadas


def achar_posts(texto):
    """Todos os objetos JSON de post no texto, com ou sem cercas ```json.

    Pode ser a resposta inteira do Claude (títulos, resumo e vários JSONs).
    Devolve (posts, resto), onde resto é o texto sem os JSONs (é ali que
    procuramos imagens anexadas)."""
    dec = json.JSONDecoder()
    posts, trechos, i = [], [], 0
    while True:
        i = texto.find("{", i)
        if i < 0:
            break
        try:
            obj, fim = dec.raw_decode(texto, i)
        except ValueError:
            i += 1
            continue
        if isinstance(obj, dict) and ("slides" in obj or "tracks" in obj):
            posts.append(obj)
            trechos.append((i, fim))
            i = fim
        else:
            i += 1
    resto, ant = [], 0
    for a, b in trechos:
        resto.append(texto[ant:a])
        ant = b
    resto.append(texto[ant:])
    return posts, "".join(resto)


def imagens_anexadas(texto):
    """Links de imagem no texto: anexos do GitHub (![](...) ou <img src=...>)."""
    urls = re.findall(r"!\[[^\]]*\]\((https://[^)\s]+)\)", texto)
    urls += re.findall(r"<img[^>]+src=\"(https://[^\"]+)\"", texto)
    vistos, saida = set(), []
    for u in urls:
        if u not in vistos:
            vistos.add(u)
            saida.append(u)
    return saida


# ----------------------------------------------------------------------------
# nomes


def ascii_minusculo(s):
    return unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()


def slug(*partes):
    s = re.sub(r"[^a-z0-9]+", "-", ascii_minusculo(" ".join(p for p in partes if p))).strip("-")
    return s[:70].rstrip("-") or "post"


def norm(s):
    """Para comparar nomes: sem acento, sem parênteses, sem 'single', 'deluxe' etc.
    Mantém letras de qualquer alfabeto (japonês, cirílico...)."""
    s = "".join(c for c in unicodedata.normalize("NFKD", s or "") if not unicodedata.combining(c)).lower()
    s = re.sub(r"\(.*?\)|\[.*?\]", " ", s)
    s = re.sub(r"\s-\s(single|ep)$", " ", s)
    s = re.sub(r"\b(single|ep|deluxe|remaster(ed)?|edition|version|expanded|anniversary)\b", " ", s)
    s = s.replace("&", " and ")
    s = re.sub(r"[\W_]+", " ", s)
    return " ".join(s.split())


def nomes(s):
    """As formas de um nome do JSON: o de fora e os de dentro dos parênteses.
    "Chronostasis (クロノスタシス)" → ["Chronostasis", "クロノスタシス"]. A loja do
    Brasil devolve o nome em japonês; a dos EUA, em inglês: vale qualquer um."""
    s = s or ""
    fora = " ".join(re.sub(r"\(.*?\)|\[.*?\]", " ", s).split())
    dentro = [" ".join((a or b).split()) for a, b in re.findall(r"\((.*?)\)|\[(.*?)\]", s)]
    saida = []
    for v in [fora] + dentro:
        if v and v not in saida:
            saida.append(v)
    return saida or [s]


def parecido(da_loja, do_json):
    a = norm(da_loja)
    return bool(a) and any(a == b or a in b or b in a for b in (norm(v) for v in nomes(do_json)) if b)


def termos(artista, outro):
    """Os termos de busca: cada forma do artista com cada forma da música (ou do álbum)."""
    saida = []
    for a in nomes(artista):
        for o in nomes(outro):
            t = f"{a} {o}"
            if t not in saida:
                saida.append(t)
    return saida


# ----------------------------------------------------------------------------
# capa e prévia


def arte_grande(url):
    """A arte do iTunes vem em 100x100; o mesmo endereço serve em 1500x1500."""
    return re.sub(r"/\d+x\d+(bb)?\.(jpg|png|webp)$", "/1500x1500bb.jpg", url)


def itunes(termo, entidade):
    for pais in ("BR", "US"):
        q = urllib.parse.urlencode({"term": termo, "entity": entidade, "media": "music", "limit": 25, "country": pais})
        try:
            res = json_de("https://itunes.apple.com/search?" + q).get("results", [])
        except Exception:
            res = []
        if res:
            yield pais, res


def buscar_faixa(artista, faixa, album):
    """Capa e prévia de uma música: dict com capa, previa, fonte e aviso (o que faltar fica None).

    A capa é a do álbum do JSON. Se a faixa só aparece num single ou numa
    coletânea, procura o álbum à parte; se nem assim, usa a capa de onde a
    faixa saiu e avisa."""
    achado = {"capa": None, "previa": None, "fonte": None, "aviso": None}
    reserva = None  # (capa, fonte, nome do disco)
    for termo in termos(artista, faixa):
        for pais, res in itunes(termo, "song"):
            boas = [r for r in res if parecido(r.get("artistName"), artista) and parecido(r.get("trackName"), faixa)]
            if not boas:
                continue
            do_album = [r for r in boas if album and parecido(r.get("collectionName"), album)]
            r = (do_album or boas)[0]
            achado["previa"] = r.get("previewUrl")
            par = (arte_grande(r.get("artworkUrl100", "")), f"iTunes ({r.get('artistName')} — {r.get('collectionName')})", r.get("collectionName"))
            if do_album or not album:
                achado["capa"], achado["fonte"] = par[:2]
            elif not reserva:
                reserva = par
            if achado["capa"]:
                break
        if achado["capa"]:
            break
    if not achado["previa"] or not (achado["capa"] or reserva):
        for a in nomes(artista):
            for f in nomes(faixa):
                try:
                    q = urllib.parse.urlencode({"q": f'artist:"{a}" track:"{f}"', "limit": 15})
                    res = json_de("https://api.deezer.com/search?" + q).get("data", [])
                except Exception:
                    res = []
                boas = [r for r in res if parecido(r.get("artist", {}).get("name"), artista) and parecido(r.get("title"), faixa)]
                if not boas:
                    continue
                do_album = [r for r in boas if album and parecido(r.get("album", {}).get("title"), album)]
                r = (do_album or boas)[0]
                achado["previa"] = achado["previa"] or r.get("preview")
                par = (r["album"].get("cover_xl"), f"Deezer ({r['artist'].get('name')} — {r['album'].get('title')})", r["album"].get("title"))
                if not achado["capa"] and (do_album or not album):
                    achado["capa"], achado["fonte"] = par[:2]
                elif not achado["capa"] and not reserva:
                    reserva = par
                break
    if album and not achado["capa"]:
        a = buscar_album(artista, album)
        if a:
            achado["capa"], achado["fonte"] = a["capa"], a["fonte"]
    if not achado["capa"] and reserva:
        achado["capa"], achado["fonte"] = reserva[:2]
        achado["aviso"] = (f"capa: o nome do álbum do JSON (“{album}”) não bateu com o da loja; usei a do disco "
                           f"de onde a faixa saiu (“{reserva[2]}”). Confira.")
    return achado


def buscar_album(artista, album):
    """Capa de um álbum (iTunes, depois Deezer)."""
    for termo in termos(artista, album):
        for pais, res in itunes(termo, "album"):
            boas = [r for r in res if parecido(r.get("artistName"), artista) and parecido(r.get("collectionName"), album)]
            if boas:
                r = boas[0]
                return {"capa": arte_grande(r.get("artworkUrl100", "")), "fonte": f"iTunes ({r.get('artistName')} — {r.get('collectionName')})"}
    try:
        q = urllib.parse.urlencode({"q": f'artist:"{artista}" album:"{album}"', "limit": 15})
        res = json_de("https://api.deezer.com/search/album?" + q).get("data", [])
    except Exception:
        res = []
    for r in res:
        if parecido(r.get("artist", {}).get("name"), artista) and parecido(r.get("title"), album):
            return {"capa": r.get("cover_xl"), "fonte": f"Deezer ({r['artist'].get('name')} — {r.get('title')})"}
    return {}


# ----------------------------------------------------------------------------
# foto do slide 4


def resolver_commons(url):
    """Página de arquivo do Wikimedia Commons (ou da Wikipédia) → a imagem em 1600 px e o crédito."""
    m = re.search(r"/wiki/(?:[^/]*#/media/)?(?:File|Ficheiro|Arquivo|Imagem|Image):([^?#]+)", url)
    if not m or not re.search(r"(wikimedia|wikipedia)\.org", url):
        return url, None
    titulo = "File:" + urllib.parse.unquote(m.group(1)).replace("_", " ")
    q = urllib.parse.urlencode({"action": "query", "titles": titulo, "prop": "imageinfo", "iiprop": "url|extmetadata",
                                "iiurlwidth": 1600, "format": "json", "formatversion": 2})
    pag = json_de("https://commons.wikimedia.org/w/api.php?" + q)["query"]["pages"][0]
    info = pag["imageinfo"][0]
    meta = info.get("extmetadata", {})
    autor = re.sub(r"<[^>]+>", "", meta.get("Artist", {}).get("value", "")).strip()
    licenca = meta.get("LicenseShortName", {}).get("value", "").strip()
    credito = " · ".join(p for p in (autor, licenca) if p) or None
    return info.get("thumburl") or info["url"], credito


# ----------------------------------------------------------------------------
# waveform (a mesma conta do server.py, sobre a prévia de 30 s)


def picos(wav_path, n=WAVEFORM_N):
    with wave.open(str(wav_path), "rb") as wf:
        raw = wf.readframes(wf.getnframes())
    amostras = array.array("h")
    amostras.frombytes(raw)
    total = len(amostras)
    if total == 0:
        return None
    bloco, saida = total / n, []
    for i in range(n):
        s, e = int(i * bloco), max(int((i + 1) * bloco), int(i * bloco) + 1)
        seg = amostras[s:e]
        saida.append(math.sqrt(sum(v * v for v in seg) / len(seg)) if seg else 0.0)
    mx = max(saida) or 1.0
    return [round(p / mx, 3) for p in saida]


def realcar(w):
    """Num trecho de 30 s de música masterizada o volume quase não varia: todas as
    barras ficavam acima de 40% e o slide virava um bloco. Espalha do percentil 5
    ao máximo (com uma curva leve), como a waveform do no repeat."""
    if not w:
        return w
    s = sorted(w)
    lo, hi = s[int(len(s) * 0.05)], s[-1]
    if hi - lo < 1e-6:
        return w
    return [round(0.12 + 0.88 * max(0.0, min(1.0, (x - lo) / (hi - lo))) ** 1.3, 3) for x in w]


def waveform_da_previa(url):
    if not shutil.which("ffmpeg"):
        raise RuntimeError("ffmpeg não está instalado")
    dados, _ = baixar(url)
    with tempfile.TemporaryDirectory() as d:
        src, wav = Path(d) / "previa", Path(d) / "previa.wav"
        src.write_bytes(dados)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-ac", "1", "-ar", "8000", "-f", "wav", str(wav)],
                       check=True, timeout=120)
        return realcar(picos(wav))


# ----------------------------------------------------------------------------
# um post


def salvar_imagem(url, pasta, nome):
    dados, tipo = baixar(url)
    ext = EXTENSOES.get(tipo)
    if not ext:
        raise ValueError(f"não é imagem ({tipo or 'sem tipo'})")
    for velho in pasta.glob(nome + ".*"):
        velho.unlink()
    (pasta / (nome + ext)).write_bytes(dados)
    return nome + ext


def preparar(post, anexo=None, issue=None):
    """Grava posts/<nome>/ e devolve o resumo para o comentário."""
    notas = "tracks" in post and "slides" not in post
    artista = post.get("artist") or ""
    if notas:
        nome = slug(artista, post.get("album"), "notas")
        titulo = f"{post.get('album') or '?'} — {artista} (cartão de notas)"
    else:
        nome = slug(artista, post.get("song"))
        titulo = f"{post.get('song') or '?'} — {artista}"
    pasta = POSTS / nome
    pasta.mkdir(parents=True, exist_ok=True)
    imagens = post.get("imagens") if isinstance(post.get("imagens"), dict) else {}
    prep = {"tipo": "notas" if notas else "musica", "titulo": titulo, "issue": issue,
            "quando": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "capa": None, "foto": None, "slides23": None, "waveform": None, "credito_foto": None,
            "fontes": {}, "avisos": []}

    # capa: o link do JSON manda; senão, a busca
    achado = {}
    try:
        if notas:
            achado = buscar_album(artista, post.get("album"))
        else:
            achado = buscar_faixa(artista, post.get("song"), post.get("album"))
    except Exception as e:
        prep["avisos"].append(f"a busca falhou ({e})")
    if achado.get("aviso") and not imagens.get("capa"):
        prep["avisos"].append(achado["aviso"])
    url_capa = imagens.get("capa") or achado.get("capa")
    if url_capa:
        try:
            prep["capa"] = salvar_imagem(url_capa, pasta, "capa")
            prep["fontes"]["capa"] = "link do JSON" if imagens.get("capa") else achado.get("fonte")
        except Exception as e:
            prep["avisos"].append(f"capa: não consegui baixar ({e}). Carregue no gerador.")
    else:
        prep["avisos"].append("capa: não achei. Carregue no gerador, em \"Capa do álbum\".")

    if not notas:
        # foto do slide 4: o link do JSON; senão, a imagem anexada à issue
        foto = imagens.get("curiosidade") or anexo
        if foto:
            try:
                url_foto, credito = resolver_commons(foto)
                prep["foto"] = salvar_imagem(url_foto, pasta, "foto")
                prep["credito_foto"] = credito
                prep["fontes"]["foto"] = "anexo da issue" if foto == anexo else "link do JSON"
            except Exception as e:
                prep["avisos"].append(f"foto do slide 4: não consegui baixar ({e}). Escolha no gerador.")
        else:
            prep["avisos"].append("foto do slide 4: não veio. O slide usa a capa; para trocar, escolha a foto no gerador.")
        if imagens.get("slides23"):
            try:
                prep["slides23"] = salvar_imagem(resolver_commons(imagens["slides23"])[0], pasta, "slides23")
            except Exception as e:
                prep["avisos"].append(f"imagem dos slides 2/3: não consegui baixar ({e}).")
        # waveform: a prévia de 30 s da busca
        if achado.get("previa"):
            try:
                prep["waveform"] = waveform_da_previa(achado["previa"])
                prep["fontes"]["waveform"] = "prévia de 30 s"
            except Exception as e:
                prep["avisos"].append(f"waveform: não consegui calcular ({e}).")
        else:
            prep["avisos"].append("waveform: sem prévia da música. O gerador usa a de sempre.")

    (pasta / "post.json").write_text(json.dumps(post, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (pasta / "preparo.json").write_text(json.dumps(prep, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return nome, prep


def refazer_indice():
    """posts/index.json sai das pastas (cada uma tem o seu preparo.json). Assim duas
    execuções ao mesmo tempo não brigam pela lista: quem salva por último refaz tudo."""
    lista = []
    for prep in POSTS.glob("*/preparo.json"):
        try:
            p = json.loads(prep.read_text(encoding="utf-8"))
        except Exception:
            continue
        lista.append({"nome": prep.parent.name, "titulo": p.get("titulo"), "tipo": p.get("tipo"), "quando": p.get("quando", "")})
    lista.sort(key=lambda p: p["quando"], reverse=True)
    POSTS.mkdir(exist_ok=True)
    (POSTS / "index.json").write_text(json.dumps(lista[:300], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def comentario(feitos, sem_post, anexos_ignorados):
    if sem_post:
        return ("Não achei nenhum JSON de post nesta issue. Cole a resposta do Claude com os blocos de JSON "
                "(pode ser a resposta inteira) e edite a issue: a automação roda de novo.\n")
    linhas = ["**Posts prontos.** Cada link abre o gerador já montado; confira e toque em \"baixar todos\".", ""]
    for nome, p in feitos:
        aba = "&aba=album" if p["tipo"] == "notas" else ""
        linhas.append(f"- [{p['titulo']}]({SITE}?post={nome}{aba})")
        fontes = [f"{k}: {v}" for k, v in p["fontes"].items()]
        if fontes:
            linhas.append(f"  - {' · '.join(fontes)}")
        if p.get("credito_foto"):
            linhas.append(f"  - crédito da foto (vai na legenda): {p['credito_foto']}")
        for a in p["avisos"]:
            linhas.append(f"  - ⚠️ {a}")
    if anexos_ignorados:
        linhas += ["", "A imagem anexada foi ignorada: com mais de um post na issue, não sei de qual é. "
                   "Abra uma issue só para esse post, ou escolha a foto no gerador."]
    linhas += ["", "Para refazer (outra capa, outra foto), edite a issue: a automação roda de novo."]
    return "\n".join(linhas) + "\n"


def main(argv):
    if len(argv) == 2 and argv[1] == "--indice":
        refazer_indice()
        return 0
    if len(argv) != 4 or argv[1] not in ("--evento", "--texto"):
        print(__doc__)
        return 2
    issue, corpo_da_issue = None, ""
    if argv[1] == "--evento":
        ev = json.loads(Path(argv[2]).read_text(encoding="utf-8"))
        if "comment" in ev:  # comentário na issue: o resto de um lote grande, ou a foto que faltou
            texto, issue = ev["comment"].get("body") or "", ev["issue"].get("number")
            corpo_da_issue = ev["issue"].get("body") or ""
        elif "issue" in ev:
            texto, issue = ev["issue"].get("body") or "", ev["issue"].get("number")
            # issue que não é de post (sem JSON e sem o título "post" do formulário): não é com a automação
            if not achar_posts(texto)[0] and not (ev["issue"].get("title") or "").strip().lower().startswith("post"):
                Path(argv[3]).write_text("", encoding="utf-8")
                return 0
        else:  # disparo manual (workflow_dispatch): o texto vem no campo "texto"
            texto = (ev.get("inputs") or {}).get("texto") or ""
    else:
        texto = Path(argv[2]).read_text(encoding="utf-8")
    posts, resto = achar_posts(texto)
    anexos = imagens_anexadas(resto)
    # comentário só com a foto: vale para o post da issue, se ela tiver um post só
    if not posts and anexos and corpo_da_issue:
        da_issue, _ = achar_posts(corpo_da_issue)
        if len(da_issue) == 1:
            posts = da_issue
        elif da_issue:
            Path(argv[3]).write_text("A foto chegou, mas esta issue tem mais de um post e não sei de qual ela é. "
                                     "Escolha a foto no gerador, no post certo.\n", encoding="utf-8")
            return 0
    if not posts and corpo_da_issue:  # comentário sem JSON e sem foto: conversa, não responde
        Path(argv[3]).write_text("", encoding="utf-8")
        return 0
    anexo = anexos[0] if anexos and len(posts) == 1 else None
    feitos = [preparar(p, anexo, issue) for p in posts]
    if feitos:
        refazer_indice()
    # as pastas que esta execução fez (o fluxo do GitHub as leva para o repositório)
    Path(argv[3]).with_name("feitos.txt").write_text("".join(n + "\n" for n, _ in feitos), encoding="utf-8")
    Path(argv[3]).write_text(comentario(feitos, not posts, bool(anexos) and len(posts) > 1), encoding="utf-8")
    for nome, p in feitos:
        print(nome, "|", p["fontes"], "|", p["avisos"])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
