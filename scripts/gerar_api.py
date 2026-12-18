"""Gera a API estática em docs/api/v1 a partir dos arquivos Markdown do repositório.

uso: python3 scripts/gerar_api.py

Não precisa dos PDFs nem de dependência externa. Rode depois de mudar qualquer texto.
"""
import json
import re
import shutil
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "docs/api/v1"
REPO = "https://github.com/pessoa736/Regulamento-ufrn/blob/main/"

DOCS = {
    "2023": dict(nome="Regulamento dos Cursos de Graduação da UFRN", total=340,
                 arquivos=sorted((RAIZ / "regulamento").glob("*.md"))),
    "2013": dict(nome="Regulamento dos Cursos Regulares de Graduação da UFRN", total=365,
                 arquivos=[RAIZ / "historico/2013-resolucao-171.md"]),
    "2009": dict(nome="Regulamento dos Cursos Regulares de Graduação da UFRN", total=346,
                 arquivos=[RAIZ / "historico/2009-resolucao-227.md"]),
    "ect": dict(nome="Regimento Interno da Escola de Ciências e Tecnologia (ECT)", total=41,
                arquivos=[RAIZ / "ect/regimento-interno.md"]),
}
NIVEIS = {"TÍTULO": "titulo", "CAPÍTULO": "capitulo", "SEÇÃO": "secao", "SUBSEÇÃO": "subsecao"}
ORDEM = list(NIVEIS.values())
NOTA = re.compile(r"\*\((.+?)\)\.?\*")


def ler(f):
    _, meta, corpo = f.read_text().split("---\n", 2)
    campos = {}
    for l in meta.strip().split("\n"):
        k, v = l.split(": ", 1)
        campos[k] = json.loads(v) if v[0] in '"[' else v
    return campos, [b for b in corpo.strip().split("\n\n") if b.strip()]


def limpo(md):
    return re.sub(r"<a id=[^>]*></a>|\*\*|~~", "", md).strip()


def classificar(t):
    """tipo, rótulo e texto sem o rótulo."""
    for tipo, er in (("caput", r"Art\.? ?\d+[ºo]?\.?"), ("paragrafo", r"(?:§ ?)?\d+[ºª]|Par[áa]gr?afo único\.?"),
                     ("inciso", r"([IVXLC]+) ?[-–]"), ("alinea", r"([a-z])\)")):
        if m := re.match(er, t):
            return tipo, m[0], t[m.end():].strip()
    return "texto", None, t


def documento(id_, d):
    artigos, estrutura, anexos = [], [], []
    ctx, art, anexo, par, inc, meta = {}, None, None, None, None, None
    for f in d["arquivos"]:
        campos, blocos = ler(f)
        meta = meta or campos
        rel = f.relative_to(RAIZ).as_posix()
        for b in blocos:
            if m := re.fullmatch(r'<a id="(anexo-[ivx]+)"></a>', b.strip()):
                anexo, art = {"id": m[1], "titulo": None, "markdown": "", "fonte_md": f"{REPO}{rel}#{m[1]}"}, None
                anexos.append(anexo)
                continue
            if anexo:
                if b.startswith("## "):
                    anexo["titulo"] = b[3:].strip()
                else:
                    anexo["markdown"] += b + "\n\n"
                continue
            if m := re.match(r"(#+) (\S+) ([IVXL]+) - (.+)", b):
                nivel = NIVEIS.get(m[2].upper())
                if nivel:
                    ctx = {k: v for k, v in ctx.items() if ORDEM.index(k) < ORDEM.index(nivel)}
                    ctx[nivel] = f"{m[2]} {m[3]} - {m[4].strip()}"
                    estrutura.append({"nivel": nivel, "nome": ctx[nivel], "artigos": []})
                    art = None
                continue
            if b.startswith(("#", ">")):
                continue
            if m := re.match(r'<a id="art-(\d+)"></a>', b):
                n = int(m[1])
                art = {"numero": n, "rotulo": None, "documento": id_, "contexto": dict(ctx), "texto": "",
                       "dispositivos": [], "alterado_por": [], "fonte_md": f"{REPO}{rel}#art-{n}"}
                artigos.append(art)
                if estrutura:
                    estrutura[-1]["artigos"].append(n)
                par = inc = None
            if art is None:
                continue
            if b.startswith("Reitoria, em Natal"):  # assinatura
                art = None
                continue
            if m := NOTA.fullmatch(b.strip()):
                art["dispositivos"][-1]["nota"] = m[1]
                if m[1].startswith("Incluídos"):  # nota no plural vale para os incisos seguidos acima
                    for x in reversed(art["dispositivos"][:-1]):
                        if x["tipo"] != "inciso" or x["nota"]:
                            break
                        x["nota"] = m[1]
                novo = re.search(r"Resolução nº ([\d/]+-\w+)", m[1])[1]
            elif b.startswith("~~"):
                m = NOTA.search(b)
                art["dispositivos"].append({"tipo": "excluido", "rotulo": re.search(r"~~(.+?)~~", b)[1],
                                            "endereco": None, "texto": None, "nota": m[1]})
                r = art["dispositivos"][-1]["rotulo"]
                art["dispositivos"][-1]["endereco"] = f"{art['rotulo']}, {r[0].lower() + r[1:]}"
                novo = re.search(r"Resolução nº ([\d/]+-\w+)", m[1])[1]
            else:
                tipo, rot, txt = classificar(limpo(b))
                nome = re.sub(r"§ +", "§", re.sub(r"[.\s]+$", "", rot or ""))
                if tipo == "caput":
                    art["rotulo"] = nome
                    end = f"{nome}, caput"
                elif tipo == "paragrafo":
                    par, inc = nome[0].lower() + nome[1:], None
                    end = f"{art['rotulo']}, {par}"
                elif tipo == "inciso":
                    inc = re.match(r"[IVXLC]+", nome)[0]
                    end = ", ".join(x for x in (art["rotulo"], par, inc) if x)
                elif tipo == "alinea":
                    end = ", ".join(x for x in (art["rotulo"], par, inc, f"alínea {nome[0]}") if x)
                else:
                    raise SystemExit(f"{rel}, art. {art['numero']}: bloco não reconhecido: {b[:80]}")
                art["dispositivos"].append({"tipo": tipo, "rotulo": nome if tipo != "inciso" else inc,
                                            "endereco": end, "texto": txt, "nota": None})
                art["texto"] += ("\n" if art["texto"] else "") + limpo(b)
                novo = None
            if novo and novo not in art["alterado_por"]:
                art["alterado_por"].append(novo)
    nums = [a["numero"] for a in artigos]
    assert nums == list(range(1, d["total"] + 1)), (id_, len(nums))
    for i, a in enumerate(artigos):
        a["anterior"] = nums[i - 1] if i else None
        a["proximo"] = nums[i + 1] if i + 1 < len(nums) else None
    return meta, artigos, estrutura, anexos


def alteracoes():
    """Lê ALTERACOES.md: antes e depois de cada dispositivo."""
    saida, res = [], None
    for b in re.split(r"\n(?=#{2,3} )", (RAIZ / "ALTERACOES.md").read_text()):
        if m := re.match(r"## Resolução nº (\S+), de (\d\d)/(\d\d)/(\d{4})", b):
            res, data = m[1], f"{m[4]}-{m[3]}-{m[2]}"
        elif m := re.match(r"### (Art\. (\d+).*?) \((.+)\)", b):
            def trecho(nome):
                t = re.search(rf"\*\*{nome}:\*\*\n\n> (.+)", b)
                return t[1] if t else None
            saida.append({"resolucao": res, "data": data, "artigo": int(m[2]), "endereco": m[1],
                          "tipo": m[3], "antes": trecho("Antes"), "depois": trecho("Depois")})
    return saida


def gravar(caminho, obj, compacto=False):
    f = SAIDA / caminho
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(obj, ensure_ascii=False, **({"separators": (",", ":")} if compacto else {"indent": 2})) + "\n")


def main():
    shutil.rmtree(SAIDA, ignore_errors=True)
    lista = []
    for id_, d in DOCS.items():
        meta, artigos, estrutura, anexos = documento(id_, d)
        ficha = {
            "id": id_, "nome": d["nome"], "resolucao": meta["numero"], "data": meta["data"],
            "situacao": meta.get("situacao"), "vigencia": meta.get("vigencia"),
            "revogada_por": meta.get("revogada_por"), "total_artigos": len(artigos),
            "pdf": meta["fonte"], "sha256_pdf": meta["sha256_pdf"],
            "links": {"indice": f"{id_}/index.json", "artigos": f"{id_}/artigos.json",
                      "artigo": f"{id_}/artigos/{{numero}}.json",
                      "anexos": f"{id_}/anexos.json" if anexos else None},
        }
        lista.append(ficha)
        gravar(f"{id_}/index.json", {**ficha, "estrutura": estrutura})
        gravar(f"{id_}/artigos.json", artigos, compacto=True)
        for a in artigos:
            gravar(f"{id_}/artigos/{a['numero']}.json", a)
        if anexos:
            gravar(f"{id_}/anexos.json", [{**x, "markdown": x["markdown"].strip()} for x in anexos])
        print(f"{id_}: {len(artigos)} artigos, {sum(len(a['dispositivos']) for a in artigos)} dispositivos, {len(anexos)} anexos")
    alt = alteracoes()
    gravar("alteracoes.json", alt)
    gravar("index.json", {
        "nome": "API do Regulamento da UFRN", "versao": "v1", "atual": "2023",
        "aviso": "Projeto pessoal, sem vínculo oficial com a UFRN. Confira o PDF oficial antes de citar.",
        "repositorio": "https://github.com/pessoa736/Regulamento-ufrn",
        "documentos": lista, "alteracoes": "alteracoes.json"})
    (RAIZ / "docs/.nojekyll").touch()
    print(f"{len(alt)} alterações")


if __name__ == "__main__":
    main()
