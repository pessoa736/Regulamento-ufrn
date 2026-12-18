"""Confere o Markdown contra os PDFs usando outro extrator (pdftotext, do poppler).

uso: python3 scripts/verificar.py --regulamento reg.pdf --ect ect.pdf [--raiz .]

Checagens:
  1. arts. 1 a 340 (regulamento) e 1 a 41 (ECT), todos uma única vez e em ordem;
  2. cada parágrafo do PDF, riscado ou não, sai igual letra por letra no pdftotext;
  3. todo parágrafo vigente está no Markdown e nenhum parágrafo sobra nele;
  4. os anexos, transcritos à mão, têm as mesmas palavras do PDF;
  5. todo link do índice aponta para uma âncora que existe.
"""
import argparse
import re
import subprocess
from pathlib import Path

from converter import blocos, ler_ect, ler_regulamento

erros = []


def checar(ok, msg):
    print(("ok    " if ok else "ERRO  ") + msg)
    if not ok:
        erros.append(msg)


def so_letras(s):
    """Tira espaços e iguala ordinais; sobra só o que está impresso."""
    s = re.sub(r"<a id=[^>]*></a>|\*\*|</?sub>", "", s)
    s = re.sub(r"\s+", "", s)
    return s.replace("º", "o").replace("°", "o")


def pdftotext(pdf, a=None, b=None):
    cmd = ["pdftotext", "-raw"] + (["-f", str(a), "-l", str(b)] if a else []) + [pdf, "-"]
    return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout


def corpo(f):
    return f.read_text().split("\n---\n", 1)[1]


def artigos(txt):
    return [int(x) for x in re.findall(r'<a id="art-(\d+)"></a>', txt)]


def conferir(nome, ps, bruto, md):
    b = so_letras(bruto)
    faltam = [p.texto[:90] for p in ps if so_letras(p.texto) not in b]
    checar(not faltam, f"{nome}: {len(ps)} parágrafos batem com o pdftotext {faltam[:5] or ''}")
    vig = [so_letras(i[1].texto) for i in blocos(ps) if i[0] == "p" and i[1].sai is None]
    no_md = [so_letras(x) for x in md.split("\n\n")
             if x.strip() and not x.lstrip().startswith(("#", "*(", "~~"))]
    checar(vig == no_md, f"{nome}: {len(no_md)} parágrafos vigentes no Markdown, na mesma ordem")
    tit = [so_letras(i[2] + "-" + i[3]) for i in blocos(ps) if i[0] == "h"]
    tit_md = [so_letras(x.lstrip("# ")) for x in md.split("\n\n") if x.lstrip().startswith("#")]
    checar(all(i[3] for i in blocos(ps) if i[0] == "h") and [t for t in tit_md if t in tit] == tit,
           f"{nome}: {len(tit)} títulos, capítulos e seções, todos com nome")


ap = argparse.ArgumentParser()
ap.add_argument("--regulamento", required=True)
ap.add_argument("--ect", required=True)
ap.add_argument("--raiz", type=Path, default=Path("."))
a = ap.parse_args()

arqs = sorted((a.raiz / "regulamento").glob("*.md"))
reg = "\n\n".join(corpo(f).strip() for f in arqs[:-1])
ect = corpo(a.raiz / "ect/regimento-interno.md")
checar(artigos(reg) == list(range(1, 341)), "regulamento: arts. 1 a 340 em ordem")
checar(artigos(ect) == list(range(1, 42)), "ECT: arts. 1 a 41 em ordem")

ps = ler_regulamento(a.regulamento)
conferir("regulamento", ps, pdftotext(a.regulamento, 1, 79), reg)
bruto = "\n".join(re.sub(r"\A\s*Anexo da Resolução.*?2015\.|\n\d\s*\Z", "", pg, flags=re.S)
                  for pg in pdftotext(a.ect).split("\f"))
conferir("ECT", ler_ect(a.ect)[3:], bruto, ect)

anx = corpo(arqs[-1])
anx = re.sub(r"\$\$.*?\$\$|^>.*?$|<a id.*?</a>", "", anx, flags=re.M)
pal = lambda s: sorted(re.findall(r"[a-zà-ú]{3,}|\d\dh\d\d", re.sub(r"</?sub>", "", s.lower())))
p_md, p_pdf = pal(anx.replace("ANEXOS", "")), pal(pdftotext(a.regulamento, 80, 82))
checar(p_md == p_pdf, f"anexos: {len(p_md)} palavras iguais às do PDF")

quebrados = []
for arq, anc in re.findall(r"\]\(([^)#]+\.md)(?:#([^)]+))?\)", (a.raiz / "INDICE.md").read_text()):
    f = a.raiz / arq
    if not f.exists() or (anc and f'<a id="{anc}"></a>' not in f.read_text()):
        quebrados.append(f"{arq}#{anc}")
checar(not quebrados, f"índice sem link quebrado {quebrados[:5] or ''}")
raise SystemExit(bool(erros))
