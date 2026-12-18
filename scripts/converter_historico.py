"""Converte os regulamentos revogados (Resoluções nº 227/2009 e nº 171/2013).

uso: python3 scripts/converter_historico.py --r2009 a.pdf --r2013 b.pdf [--saida .] [--conferir]

Cada regulamento vira um arquivo só em historico/. O PDF de 2013 tem hifenização
automática no fim das linhas; o hífen é removido quando a palavra sem ele aparece em
outro ponto dos documentos, e mantido quando é a forma com hífen que aparece.
"""
import argparse
import re
import subprocess
from collections import Counter
from pathlib import Path

from converter import ROTULO, cabecalho, sha
from extrair import linhas, paragrafos

URL = "https://sig.ufrn.br/download/sigaa/public/"
DOCS = {
    "2009": dict(
        arquivo="2009-resolucao-227.md", pdf="regulamento_dos_cursos_de_graduacao_2013.pdf",
        paginas=47, ultimo=346, tol=7, numero="227/2009-CONSEPE", data="2009-12-03", anexos="anexos-2009.md",
        vigencia="de 2010.1 até 2013.2", revogada_por="Resolução nº 171/2013-CONSEPE", trocas={}),
    "2013": dict(
        arquivo="2013-resolucao-171.md", pdf="regulamento_dos_cursos_de_graduacao_14_03_2024.pdf",
        paginas=58, ultimo=365, tol=7, numero="171/2013-CONSEPE", data="2013-11-05", anexos="anexos-2013.md",
        vigencia="de 2014.1 até 2023.2", revogada_por="Resolução nº 016/2023-CONSEPE",
        # o original numera o art. 191 como "Art. 181": a âncora segue a ordem real
        trocas={181: 191}),
}
CABECALHO = re.compile(
    r"Anexo da Resolução n[ºo ]*227|REGULAMENTO DOS CURSOS REGULARES DE GRADUAÇÃO DA UFRN$|\(Anexo da Resolução nº 171")
NIVEL = re.compile(r"(TÍTULO|CAPÍTULO|SEÇÃO|Seção|SUBSEÇÃO|Subseção) [IVXL]+$")
GRAU = {"TÍTULO": 2, "CAPÍTULO": 3, "SEÇÃO": 4, "SUBSEÇÃO": 5}
ART = re.compile(r"Art\.? ?(\d+)[ºo]?\.?")
PALAVRA = r"[^\W\d_]+"
# só aparecem quebradas no fim da linha; o hífen faz parte da palavra
COM_HIFEN = {"vice-versa", "co-requisitos", "didático-pedagógicas"}


def vocabulario(todas):
    """Palavras que aparecem fora da quebra de linha, com e sem hífen."""
    v = Counter()
    for ls in todas:
        for l in ls:
            t = re.sub(rf"{PALAVRA}(-{PALAVRA})*-$", "", l.texto)
            v.update(w.lower() for w in re.findall(rf"{PALAVRA}(?:-{PALAVRA})*", t))
    return v


class Juntador:
    def __init__(self, vocab):
        self.vocab, self.duvidas = vocab, []

    def __call__(self, partes):
        s = ""
        for p in partes:
            a = re.search(rf"((?:{PALAVRA}-)*{PALAVRA})-$", s)
            b = re.match(rf"{PALAVRA}(-{PALAVRA})*", p)
            if a and b:
                com, sem = f"{a[1]}-{b[0]}".lower(), f"{a[1]}{b[0]}".lower()
                nc, ns = self.vocab[com], self.vocab[sem]
                if com not in COM_HIFEN and (nc and ns or not nc and not ns):
                    self.duvidas.append((com, nc, ns))
                # ênclise (-se, -lhe, -lo) é hífen de verdade; o resto sem registro é só quebra
                fica = nc > ns or com in COM_HIFEN or (not ns and re.fullmatch(r"(se|lhe|lhes|lo|la|los|las)", b[0]) is not None)
                s = (s if fica else s[:-1]) + p
            else:
                s += (" " if s else "") + p
        return re.sub(r"\s+", " ", s).strip()


def ler(pdf, d, junta):
    ls = [l for l in linhas(pdf, range(1, d["paginas"] + 1), d["tol"])
          if not (l.pagina > 1 and l.topo < 70 and CABECALHO.match(l.texto))]
    if d["numero"].startswith("227"):  # a primeira página tem margem maior
        for l in ls:
            if l.pagina == 1:
                l.x0 -= 28.4
                l.x1 -= 28.4
    ps = paragrafos(ls, 56.6, 92, 297.8, abre_com=r"[IVX]+ [-–] |§|[a-f]\) ", juntar=junta)
    for ant, p in zip(ps, ps[1:]):  # nome de seção um pouco fora do centro
        if NIVEL.match(ant.texto) and p.texto.isupper():
            p.tipo = "titulo"
    return ls, ps


def itens(ps):
    i = 0
    while i < len(ps):
        p = ps[i]
        if NIVEL.match(p.texto):
            nome = []
            assert ps[i + 1].tipo == "titulo", f"título sem nome: {p.texto}"
            while i + 1 < len(ps) and ps[i + 1].tipo == "titulo" and not NIVEL.match(ps[i + 1].texto):
                i += 1
                nome.append(ps[i].texto)
            yield "h", GRAU[p.texto.split()[0].upper()], p.texto, " ".join(nome)
        else:
            yield "p", p.texto
        i += 1


def gerar(ano, pdf, d, ps, saida):
    corpo, arts, anexo = [f"# Resolução nº {d['numero']}", (
        f"> [!WARNING]\n> **Regulamento revogado.** Valeu {d['vigencia']} e foi substituído pela "
        f"{d['revogada_por']}.\n> O texto em vigor está em [`regulamento/`](../INDICE.md).")], [], False
    for it in itens(ps):
        if it[0] == "h":
            if not anexo:
                corpo.append("# REGULAMENTO DOS CURSOS REGULARES DE GRADUAÇÃO DA UFRN")
                anexo = True
            corpo.append(f"{'#' * it[1]} {it[2]} - {it[3]}")
            continue
        t = it[1]
        if m := ART.match(t):
            n = int(m[1])
            if anexo:
                if n in d["trocas"] and n in arts:
                    n = d["trocas"][n]
                arts.append(n)
            t = f'<a id="{"art" if anexo else "resolucao-art"}-{n}"></a>**{m[0]}**{t[m.end():]}'
        elif ROTULO.match(t) or re.match(r"(§ ?\d+[ºª]|Par[áa]gr?afo único\.)", t):
            t = re.sub(r"^(§ ?\d+[ºª]|Par[áa]gr?afo único\.)", r"**\1**", t)
        corpo.append(t)
    assert arts == list(range(1, d["ultimo"] + 1)), [x for x in range(1, d["ultimo"] + 1) if arts.count(x) != 1]
    anx = (Path(__file__).parent / "modelos" / d["anexos"]).read_text()
    f = saida / "historico" / d["arquivo"]
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(cabecalho(
        titulo=f"Regulamento dos Cursos Regulares de Graduação da UFRN ({ano})", tipo="Regulamento",
        numero=d["numero"], data=d["data"],
        ementa="Aprova o Regulamento dos Cursos Regulares de Graduação da Universidade Federal do Rio Grande do Norte.",
        situacao="Revogada", vigencia=d["vigencia"], revogada_por=d["revogada_por"], artigos=f"1-{d['ultimo']}",
        fonte=URL + d["pdf"], sha256_pdf=sha(pdf)) + "\n\n".join(corpo) + "\n\n" + anx)
    return f


def conferir(pdf, d, ps, f):
    """Compara com o pdftotext, sem espaços, hífens e ordinais."""
    def letras(s):
        return re.sub(r"[\sº°ª\-\u00ad]|(?<=\d)o(?=\W|[A-ZÀ-Ú])", "", s)
    bruto = []
    for n in range(1, d["paginas"] + 1):
        pg = subprocess.run(["pdftotext", "-layout", "-f", str(n), "-l", str(n), pdf, "-"],
                            capture_output=True, text=True, check=True).stdout
        bruto += [l for l in pg.split("\n") if re.sub(r"\so?\s*$", "", l).strip()
                  and not (n > 1 and CABECALHO.match(l.strip()))]
    alvo = Counter(re.findall(r"[^\W\d_]", "".join(bruto).replace("ª", "").replace("º", "")))
    tido = Counter(re.findall(r"[^\W\d_]", "".join(p.texto for p in ps).replace("ª", "").replace("º", "")))
    dif = {k: (alvo[k], tido[k]) for k in alvo | tido if alvo[k] != tido[k]}
    md = f.read_text().split("\n---\n", 1)[1]
    limpo = letras(re.sub(r"<a id=[^>]*></a>|[*#]", "", md))
    fora = [p.texto[:80] for p in ps if letras(p.texto) not in limpo]
    print(f"{f.name}: {len(ps)} parágrafos, {sum(tido.values())} letras; diferença: {dif or 'nenhuma'}; fora do Markdown: {fora or 'nada'}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--r2009", required=True)
    ap.add_argument("--r2013", required=True)
    ap.add_argument("--saida", type=Path, default=Path("."))
    ap.add_argument("--conferir", action="store_true")
    a = ap.parse_args()
    pdfs = {"2009": a.r2009, "2013": a.r2013}
    brutas = {k: list(linhas(pdfs[k], range(1, d["paginas"] + 1), d["tol"])) for k, d in DOCS.items()}
    vocab = vocabulario(brutas.values())
    for ano, d in DOCS.items():
        junta = Juntador(vocab)
        _, ps = ler(pdfs[ano], d, junta)
        f = gerar(ano, pdfs[ano], d, ps, a.saida)
        print(f)
        if a.conferir:
            conferir(pdfs[ano], d, ps, f)
            print("  hifens sem prova nos documentos:", sorted({(c, n, s) for c, n, s in junta.duvidas}))
