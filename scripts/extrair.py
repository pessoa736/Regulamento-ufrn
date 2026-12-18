"""Lê os PDFs oficiais e devolve parágrafos com texto, posição e marca de riscado.

O PDF do regulamento é uma versão "compilada": a redação antiga aparece riscada,
seguida da redação nova e de uma nota azul dizendo qual resolução alterou.
O risco é desenhado como linhas horizontais no meio das letras, então dá para
saber com segurança o que está riscado comparando as coordenadas.
"""
import re
from dataclasses import dataclass, field

import pdfplumber


@dataclass
class Linha:
    pagina: int
    x0: float
    x1: float
    topo: float
    texto: str
    riscado: float  # fração dos caracteres riscados
    italico: bool


@dataclass
class Paragrafo:
    tipo: str  # "texto", "titulo" ou "nota"
    texto: str
    pagina: int
    riscado: bool = False
    italico: bool = False
    parcial: bool = False  # risco cobre só parte do texto: precisa de revisão humana
    linhas: list = field(default_factory=list)


def _linhas_da_pagina(pg, n, tol):
    """Agrupa caracteres em linhas pela base, tolerando sobrescritos."""
    chars = [c for c in pg.chars if c["text"].strip()]
    chars.sort(key=lambda c: (c["bottom"], c["x0"]))
    grupos = []
    for c in sorted(chars, key=lambda c: -c["size"]):  # letras grandes primeiro
        for g in grupos:  # tol, em pt, cobre sobrescrito e subscrito
            if abs(c["matrix"][5] - g["base"]) <= tol:
                g["cs"].append(c)
                break
        else:
            grupos.append({"topo": c["top"], "base": c["matrix"][5], "cs": [c]})
    riscos = [l for l in pg.lines if abs(l["top"] - l["bottom"]) < 0.5]
    for g in sorted(grupos, key=lambda g: -g["base"]):
        cs = sorted(g["cs"], key=lambda c: c["x0"])
        espacos = [c for c in pg.chars if not c["text"].strip()
                   and abs(c["matrix"][5] - g["base"]) <= tol]
        txt, ant, nr = "", None, 0
        maior = max(c["size"] for c in cs)
        for c in cs:
            if ant is not None:
                a, b = ant["x1"], c["x0"]
                tem = any(a - 1 <= (e["x0"] + e["x1"]) / 2 <= b + 1 for e in espacos)
                if b - a > 1.5 or (tem and b - a > 0.8):
                    txt += " "
            t = c["text"]
            if t == "o" and c["size"] < maior * 0.8:
                t = "º"  # ordinal digitado como "o" sobrescrito
            txt += t
            ant = c
            mx, h = (c["x0"] + c["x1"]) / 2, c["bottom"] - c["top"]
            if any(r["x0"] - .5 <= mx <= r["x1"] + .5 and
                   c["top"] + .3 * h < r["top"] < c["bottom"] - .15 * h for r in riscos):
                nr += 1
        ital = sum("Italic" in c["fontname"] for c in cs) > len(cs) / 2
        yield Linha(n, cs[0]["x0"], cs[-1]["x1"], g["topo"], txt, nr / len(cs), ital)


def linhas(pdf, paginas=None, tol=5):
    with pdfplumber.open(pdf) as doc:
        for n, pg in enumerate(doc.pages, 1):
            if paginas is None or n in paginas:
                yield from _linhas_da_pagina(pg, n, tol)


def juntar(partes):
    """Junta as linhas de um parágrafo; hífen colado no fim da linha não ganha espaço."""
    s = ""
    for p in partes:
        if s and not re.search(r"\w-$", s):
            s += " "
        s += p
    return re.sub(r"\s+", " ", s).strip()


def paragrafos(linhas, margem, recuo, centro, abre_com=None, juntar=juntar):
    """Monta parágrafos: linha recuada abre um novo; linha centrada é título."""
    ps = []
    for l in linhas:
        meio = (l.x0 + l.x1) / 2
        centrada = abs(meio - centro) < 6 and (
            l.x0 > recuo + 8 or (ps and ps[-1].tipo == "titulo" and l.texto.isupper()))
        bloco = (ps and ps[-1].tipo == "texto" and l.x0 > recuo + 50
                 and abs(ps[-1].linhas[-1].x0 - l.x0) < 1)  # ementa, alinhada à direita
        abre = not bloco and l.x0 > margem + 25 or (abre_com and re.match(abre_com, l.texto))
        if centrada:
            tipo = "titulo"
        elif re.match(r"\((Redação|Inserid|Incluíd|Excluíd)", l.texto):
            tipo = "nota"
        else:
            tipo = "texto"
        if abre or tipo != "texto" or not ps or ps[-1].tipo == "titulo":
            ps.append(Paragrafo(tipo, "", l.pagina, linhas=[l]))
        else:
            ps[-1].linhas.append(l)
    for p in ps:
        p.texto = juntar(x.texto for x in p.linhas)
        # corrige só espaços perdidos/sobrando em volta de pontuação, não palavras
        p.texto = re.sub(r" ([,;.)])", r"\1", p.texto)
        total = sum(len(x.texto) for x in p.linhas)
        p.riscado = sum(x.riscado * len(x.texto) for x in p.linhas) / total > .6
        p.italico = sum(x.italico * len(x.texto) for x in p.linhas) / total > .5
        p.parcial = .05 < sum(x.riscado * len(x.texto) for x in p.linhas) / total < .9
    return ps
