# Regulamento da graduação da UFRN em Markdown

O Regulamento dos Cursos de Graduação da UFRN (Resolução nº 016/2023-CONSEPE), convertido do PDF oficial
para Markdown, com índice por artigo e histórico de mudanças no git. Vale para **todos os cursos de
graduação da UFRN**. O regimento interno da Escola de Ciências e Tecnologia (ECT) está na pasta `ect/`.

Inspirado no [ctresb/leis](https://github.com/ctresb/leis).

> [!IMPORTANT]
> Projeto pessoal, sem vínculo oficial com a UFRN. Os textos são informativos e não substituem a
> publicação oficial. Confira o PDF da fonte antes de usar em requerimento ou recurso.

## Por onde começar

- **[INDICE.md](INDICE.md)**: todos os artigos, por título e capítulo, com link direto
- **[ALTERACOES.md](ALTERACOES.md)**: o antes e o depois de cada dispositivo alterado

| Quero saber sobre | Onde está |
| --- | --- |
| Média para passar e reposição | [arts. 113 a 121](regulamento/06-avaliacao-de-aprendizagem.md#art-113) |
| Revisão de nota | [art. 107](regulamento/06-avaliacao-de-aprendizagem.md#art-107) |
| Quebra (flexibilização) de pré-requisito | [arts. 87 e 88](regulamento/04-componentes-curriculares.md#art-87) |
| Reingresso em curso de formação associada | [art. 137](regulamento/08-formas-de-ingresso.md#art-137) |
| Ordem de prioridade na matrícula | [art. 215](regulamento/12-procedimentos-academicos.md#art-215) |
| Trancamento de matrícula em disciplina | [arts. 224 a 226](regulamento/12-procedimentos-academicos.md#art-224) |
| Aproveitamento de estudos | [arts. 248 a 253](regulamento/13-registros-academicos.md#art-248) |
| Suspensão de curso | [arts. 280 a 283](regulamento/14-situacoes-especiais.md#art-280) |
| Cancelamento e prazo máximo | [arts. 293 a 306](regulamento/14-situacoes-especiais.md#art-293) |
| Cálculo de MC, MCN, IEA e IEAN | [Anexo II](regulamento/17-anexos.md#anexo-ii) |

## Estrutura

```
regulamento/                um arquivo por título, com cabeçalho YAML
ect/regimento-interno.md    regimento da ECT (anexo da Resolução nº 029/2015-CONSUNI)
INDICE.md                   gerado
ALTERACOES.md               gerado
scripts/                    conversão e conferência
```

Para citar um artigo, use a âncora `#art-N`, por exemplo `regulamento/12-procedimentos-academicos.md#art-215`.

## Histórico

Cada resolução é um commit com a data em que foi aprovada, então o `git diff` mostra o que ela mudou:

| Data | Ato | Efeito |
| --- | --- | --- |
| 07/12/2015 | Resolução nº 029/2015-CONSUNI | regimento interno da ECT |
| 04/07/2023 | Resolução nº 016/2023-CONSEPE | texto original do regulamento |
| 26/09/2023 | Resolução nº 019/2023-CONSEPE | 3 dispositivos |
| 18/03/2025 | Resolução nº 029/2025-CONSEPE | 39 dispositivos |

```sh
git log --oneline -- regulamento
git log -p -- regulamento/12-procedimentos-academicos.md
```

As versões anteriores foram reconstruídas a partir do PDF compilado, que traz a redação antiga riscada ao
lado da nova. Não foram conferidas com as publicações originais no DOU e no Boletim de Serviço.

## Fontes

| Documento | PDF | SHA-256 do arquivo convertido |
| --- | --- | --- |
| Regulamento | [SIGAA](https://sig.ufrn.br/download/sigaa/public/regulamento_dos_cursos_de_graduacao.pdf) | `2e6b654368a063f82d92ac7896485e0c105784298af7b8d616dd3f6ecf59eecc` |
| Regimento da ECT | [ECT](https://www.ect.ufrn.br/wp-content/uploads/2024/01/regimento-interno-ECT.pdf) | `8ddd290811c4f5baddb5ac56506ea7f77696e2b657fcc4d6d84c627d9d165df3` |

PDFs obtidos em 18/12/2026. O regulamento vai até a Resolução nº 029/2025-CONSEPE, a última que o PDF
registra. O regimento da ECT é o de 2015, que em 18/12/2026 ainda era o publicado na
[página da escola](https://www.ect.ufrn.br/sobre-a-ect/).

## Esquisitices do original

Erros do PDF foram mantidos, não corrigidos:

- falta o símbolo § no novo §3º do art. 32 e no novo §2º do art. 290;
- o novo §3º do art. 32 aparece como "redação dada", mas não há redação anterior; aqui consta como incluído;
- o Anexo II escreve "IECH" uma vez, provável resto da sigla antiga do FECH;
- a fórmula do desvio padrão, no Anexo II, aparece cortada na página. A imagem embutida no PDF está
  completa, e foi dela que saiu a transcrição.

As fórmulas do Anexo II eram imagens e foram transcritas à mão para LaTeX.

## Refazer a conversão

Precisa de Python 3 e, para a conferência, do `pdftotext` (poppler).

```sh
pip install -r requirements.txt
python3 scripts/converter.py --regulamento regulamento.pdf --ect regimento-ect.pdf
python3 scripts/verificar.py --regulamento regulamento.pdf --ect regimento-ect.pdf
```

`verificar.py` confere se os 340 artigos do regulamento e os 41 do regimento estão presentes e em ordem,
e compara cada parágrafo com o texto extraído por outro programa.

Quando sair uma resolução nova, acrescente-a em `RESOLUCOES` e `DATAS`, em `scripts/converter.py`.

## Direitos

Os textos são atos oficiais e, pelo art. 8º, IV, da Lei nº 9.610/1998, não têm proteção de direito autoral.
