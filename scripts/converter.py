"""Converte os PDFs oficiais em Markdown.

uso: python3 scripts/converter.py --regulamento reg.pdf --ect ect.pdf [--versao N] [--saida .]

--versao escolhe qual redação do regulamento gerar:
  0 = texto original (Resolução nº 016/2023)
  1 = com as mudanças da Resolução nº 019/2023
  2 = com as mudanças da Resolução nº 029/2025 (padrão, texto vigente no PDF)
"""
import argparse
import hashlib
import json
import re
import unicodedata
from pathlib import Path

from extrair import linhas, paragrafos

URL_REG = "https://sig.ufrn.br/download/sigaa/public/regulamento_dos_cursos_de_graduacao.pdf"
URL_ECT = "https://www.ect.ufrn.br/wp-content/uploads/2024/01/regimento-interno-ECT.pdf"
RESOLUCOES = ["016/2023", "019/2023", "029/2025"]
DATAS = {"019/2023": "2023-09-26", "029/2025": "2025-03-18"}

ART = re.compile(r"Art\. ?(\d+)[ºo]?\.?")
ROTULO = re.compile(r"(Art\. ?\d+[ºo]?\.?|§ ?\d+[ºo]|Parágrafo único\.)")
NIVEL = [("TÍTULO", 1), ("CAPÍTULO", 2), ("SEÇÃO", 3), ("Seção", 3), ("Subseção", 4)]


def ler_regulamento(pdf):
    """Parágrafos dos arts. 1 a 340, cada um com a versão em que entrou e em que saiu."""
    ps = paragrafos(linhas(pdf, range(1, 80)), 56.6, 92.6, 311.8)
    saida, desde_nota = [], []
    for p in ps:
        p.entra, p.sai, p.nota_entra, p.nota_sai = 0, None, None, None
        if p.parcial:
            raise SystemExit(f"p. {p.pagina}: risco parcial, revisar à mão: {p.texto[:80]}")
        if p.tipo != "nota":
            saida.append(p)
            desde_nota.append(p)
            continue
        v = RESOLUCOES.index(re.search(r"nº (\d+/\d+)", p.texto).group(1))
        riscados = [q for q in desde_nota if q.riscado]
        if p.texto.startswith("(Exclu"):
            assert riscados, p.texto
        else:
            if re.match(r"\((Incluídos|Inseridos)", p.texto):
                novos = [q for q in desde_nota if q.italico and not q.riscado]
            else:
                novos = [desde_nota[-1]]
            for q in novos:
                assert not q.riscado, q.texto
                q.entra = v
            novos[-1].nota_entra = p.texto
        for q in riscados:
            q.sai = v
        if riscados and p.texto.startswith("(Exclu"):
            riscados[-1].nota_sai = p.texto
        desde_nota = []
    for p in saida:
        assert p.riscado == (p.sai is not None), f"riscado sem nota: {p.texto[:80]}"
        assert not (p.italico and p.entra == 0), f"redação nova sem nota: {p.texto[:80]}"
    enderecar(saida)
    return saida


def enderecar(ps):
    """Anota em cada parágrafo o endereço dele: 'Art. 143, §1º, II'."""
    art = par = inc = None
    for p in ps:
        t = p.texto
        if p.tipo == "titulo":
            p.end = None
            continue
        if m := ART.match(t):
            art, par, inc = int(m[1]), None, None
        elif m := re.match(r"§? ?(\d+)º", t):
            par, inc = f"§{m[1]}º", None
        elif t.startswith("Parágrafo único"):
            par, inc = "parágrafo único", None
        elif m := re.match(r"([IVXLC]+) ?[-–]", t):
            inc = m[1]
        elif m := re.match(r"([a-z])\)", t):
            inc = (inc or "").split(",")[0] + f", {m[1]}"
        p.art = art
        n = None if art is None else f"Art. {art}" + ("º" if art < 10 else "")
        p.end = None if n is None else ", ".join(
            [n] + [x for x in (par, inc) if x]) + ("" if par or inc else ", caput")


def nivel(t):
    for pre, n in NIVEL:
        if t.startswith(pre + " "):
            return n
    return None


def blocos(ps):
    """Une 'TÍTULO I' com a linha do nome e separa o conteúdo em itens simples."""
    itens, i = [], 0
    while i < len(ps):
        p = ps[i]
        if p.tipo == "titulo" and nivel(p.texto):
            nome = []
            j = i + 1
            while j < len(ps) and ps[j].tipo == "titulo" and not nivel(ps[j].texto):
                nome.append(ps[j].texto)
                j += 1
            itens.append(("h", nivel(p.texto), p.texto, " ".join(nome)))
            i = j
        else:
            itens.append(("p", p))
            i += 1
    return itens


def md_paragrafo(p, versao):
    if p.entra > versao:
        return None
    if p.sai is not None and p.sai <= versao:
        if p.nota_sai:
            rot = " e ".join(getattr(p, "rotulos", [p.end.split(", ", 1)[1].split(",")[0]]))
            return f"~~{rot[0].upper() + rot[1:]}~~ *{p.nota_sai}*"
        return None
    t = ROTULO.sub(lambda m: f"**{m[0]}**", p.texto, count=1) if ROTULO.match(p.texto) else p.texto
    if m := ART.match(p.texto):
        t = f'<a id="art-{m[1]}"></a>{t}'
    if p.nota_entra:
        t += f"\n\n*{p.nota_entra}*"
    return t


def cabecalho(**campos):
    def v(x):
        return x if isinstance(x, str) and re.fullmatch(r"\d{4}-\d\d-\d\d", x) else json.dumps(x, ensure_ascii=False)
    return "---\n" + "\n".join(f"{k}: {v(x)}" for k, x in campos.items() if x is not None) + "\n---\n"


def slug(s):
    s = unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def faixa(arts):
    return None if not arts else (f"{min(arts)}-{max(arts)}" if len(set(arts)) > 1 else f"{arts[0]}")


def sha(f):
    return hashlib.sha256(Path(f).read_bytes()).hexdigest()


def gerar_regulamento(ps, versao, pdf, saida):
    # os dois §§ excluídos do art. 176 dividem uma nota só
    grupo = []
    for p in ps:
        if p.sai is not None and p.tipo == "texto":
            grupo.append(p.end.split(", ", 1)[1].split(",")[0])
            if p.nota_sai:
                p.rotulos = grupo
                grupo = []
            continue
        grupo = []
    partes, atual = [], {"num": 0, "titulo": "Resolução nº 016/2023-CONSEPE", "itens": []}
    for it in blocos(ps):
        if it[0] == "h" and it[1] == 1:
            partes.append(atual)
            atual = {"num": atual["num"] + 1, "titulo": f"{it[2]} - {it[3]}", "nome": it[3], "itens": []}
        else:
            atual["itens"].append(it)
    partes.append(atual)
    pasta = saida / "regulamento"
    pasta.mkdir(parents=True, exist_ok=True)
    comum = dict(tipo="Regulamento", numero="016/2023-CONSEPE", data="2023-07-04",
                 ementa="Atualiza o Regulamento dos Cursos de Graduação da Universidade Federal do Rio Grande do Norte - UFRN.",
                 publicacao="DOU nº 200, de 20/10/2023",
                 situacao="Em vigor", vigencia="desde 2024.1")
    fim = dict(fonte=URL_REG, sha256_pdf=sha(pdf))
    indice = []
    for pt in partes:
        arts, alt, corpo, secs = [], [], [f"# {pt['titulo']}"], []
        for it in pt["itens"]:
            if it[0] == "h":
                corpo.append(f"{'#' * it[1]} {it[2]} - {it[3]}")
                secs.append([it[1], f"{it[2]} - {it[3]}", []])
                continue
            p = it[1]
            t = md_paragrafo(p, versao)
            if t is None:
                continue
            if p.entra > 0 and p.entra <= versao or p.sai is not None and p.sai <= versao:
                r = RESOLUCOES[p.entra or p.sai] + "-CONSEPE"
                if r not in alt:
                    alt.append(r)
            if ART.match(p.texto):
                arts.append(p.art)
                if secs:
                    secs[-1][2].append(p.art)
            corpo.append(t)
        nome = f"{pt['num']:02d}-" + ("resolucao" if pt["num"] == 0 else slug(re.sub(r"^D[AEO]S? ", "", pt["nome"])))
        (pasta / f"{nome}.md").write_text(
            cabecalho(titulo=pt["titulo"], **comum, artigos=faixa(arts), alterado_por=alt or None, **fim)
            + "\n\n".join(corpo) + "\n")
        indice.append((nome, pt["titulo"], arts, secs))
    anexos = (Path(__file__).parent / "modelos/anexos.md").read_text()
    (pasta / "17-anexos.md").write_text(cabecalho(titulo="Anexos I e II", **comum, **fim) + anexos)
    return indice


def gerar_alteracoes(ps, versao, saida):
    """Antes/depois de cada dispositivo alterado."""
    out = ["# Alterações do regulamento", "",
           "Todo dispositivo que mudou desde o texto original, com a redação antiga e a nova.",
           "Gerado por `scripts/converter.py` a partir dos trechos riscados no PDF compilado."]
    for v in range(1, versao + 1):
        r = RESOLUCOES[v]
        novos = {}
        for p in ps:
            if p.end and p.entra == v:
                novos.setdefault(p.end, [None, None])[1] = p
            if p.end and p.sai == v:
                novos.setdefault(p.end, [None, None])[0] = p
        ordem = sorted(novos.items(), key=lambda kv: kv[1][0] is not None and ps.index(kv[1][0]) or ps.index(kv[1][1]))
        d = DATAS[r]
        out += ["", f"## Resolução nº {r}-CONSEPE, de {d[8:]}/{d[5:7]}/{d[:4]}", "",
                f"{len(ordem)} dispositivos."]
        for end, (a, b) in ordem:
            tipo = "nova redação" if a and b else "incluído" if b else "excluído"
            out += ["", f"### {end} ({tipo})"]
            if a:
                out += ["", "**Antes:**", "", f"> {a.texto}"]
            if b:
                out += ["", "**Depois:**", "", f"> {b.texto}"]
    (saida / "ALTERACOES.md").write_text("\n".join(out) + "\n")


def ler_ect(pdf):
    ls = [l for l in linhas(pdf)
          if not (l.topo < 45 and l.texto.startswith("Anexo da Resolução")) and not re.fullmatch(r"\d", l.texto)]
    ps = paragrafos(ls, 85, 121, 311.8, abre_com=r"[IVX]+ –|[ab]\) ")
    for i in range(len(ps) - 1, 3, -1):  # art. 25, V: a segunda linha está recuada no PDF
        if ps[i].tipo == "texto" and not re.match(r"Art\.|§|Parágrafo|[IVX]+ –|[ab]\) ", ps[i].texto):
            ps[i - 1].texto += " " + ps.pop(i).texto
    for p in ps:
        p.entra, p.sai, p.nota_entra, p.nota_sai = 0, None, None, None
    enderecar(ps)
    return ps


def gerar_ect(ps, pdf, saida):
    corpo = ["# REGIMENTO INTERNO DA ESCOLA DE CIÊNCIAS E TECNOLOGIA (ECT)"]
    arts, secs = [], []
    for it in blocos(ps[3:]):
        if it[0] == "h":
            corpo.append(f"{'#' * (it[1] + 1)} {it[2]} - {it[3]}")
            secs.append([it[1], f"{it[2]} - {it[3]}", []])
            continue
        p = it[1]
        if ART.match(p.texto):
            arts.append(p.art)
            secs[-1][2].append(p.art)
        corpo.append(md_paragrafo(p, 0))
    (saida / "ect").mkdir(parents=True, exist_ok=True)
    (saida / "ect/regimento-interno.md").write_text(cabecalho(
        titulo="Regimento Interno da Escola de Ciências e Tecnologia (ECT)", tipo="Regimento Interno",
        numero="029/2015-CONSUNI", data="2015-12-07",
        ementa="Aprova a atualização do Regimento Interno da Escola de Ciências e Tecnologia - EC&T, da UFRN.",
        versao_texto="original", artigos=faixa(arts), fonte=URL_ECT, sha256_pdf=sha(pdf))
        + "\n\n".join(corpo) + "\n")
    return secs


def gerar_indice(indice, ect, saida):
    def links(arq, arts):
        return " ".join(f"[{a}]({arq}#art-{a})" for a in arts)
    out = ["# Índice por artigo", "", "Clique no número para abrir o artigo.", "",
           "## Regulamento dos Cursos de Graduação da UFRN"]
    for nome, titulo, arts, secs in indice:
        arq = f"regulamento/{nome}.md"
        out += ["", f"### [{titulo}]({arq})"]
        soltos = [a for a in arts if not any(a in s[2] for s in secs)]
        if soltos:
            out += ["", links(arq, soltos)]
        for n, t, a in secs:
            out += ["", f"{'&emsp;' * (n - 2)}**{t}**" + (f": {links(arq, a)}" if a else "")]
    out += ["", "### [Anexos](regulamento/17-anexos.md)", "",
            "[Anexo I: horários de aula](regulamento/17-anexos.md#anexo-i)", "",
            "[Anexo II: cálculo de MC, MCN, IEA e IEAN](regulamento/17-anexos.md#anexo-ii)", "",
            "## [Regimento Interno da ECT](ect/regimento-interno.md)"]
    for n, t, a in ect:
        out += ["", f"{'&emsp;' * (n - 1)}**{t}**" + (f": {links('ect/regimento-interno.md', a)}" if a else "")]
    out += ["", "## Regulamentos revogados", "",
            "- [Resolução nº 171/2013-CONSEPE](historico/2013-resolucao-171.md), de 2014.1 até 2023.2", "",
            "- [Resolução nº 227/2009-CONSEPE](historico/2009-resolucao-227.md), de 2010.1 até 2013.2"]
    (saida / "INDICE.md").write_text("\n".join(out) + "\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--regulamento", required=True)
    ap.add_argument("--ect", required=True)
    ap.add_argument("--versao", type=int, default=2, choices=(0, 1, 2))
    ap.add_argument("--saida", type=Path, default=Path("."))
    a = ap.parse_args()
    ps = ler_regulamento(a.regulamento)
    ind = gerar_regulamento(ps, a.versao, a.regulamento, a.saida)
    if a.versao:
        gerar_alteracoes(ps, a.versao, a.saida)
    ect = gerar_ect(ler_ect(a.ect), a.ect, a.saida)
    gerar_indice(ind, ect, a.saida)
    print(f"{sum(len(i[2]) for i in ind)} artigos do regulamento, {sum(len(s[2]) for s in ect)} do regimento da ECT")
