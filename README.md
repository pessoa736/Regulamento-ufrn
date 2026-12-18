# Regulamento da graduação da UFRN em Markdown

O Regulamento dos Cursos de Graduação da UFRN (Resolução nº 016/2023-CONSEPE), convertido do PDF oficial
para Markdown, com índice por artigo e histórico de mudanças no git. Vale para **todos os cursos de
graduação da UFRN**. O regimento interno da Escola de Ciências e Tecnologia (ECT) está na pasta `ect/`.

Inspirado no [ctresb/leis](https://github.com/ctresb/leis).

> [!IMPORTANT]
> Projeto pessoal, sem vínculo oficial com a UFRN. Os textos são informativos e não substituem a
> publicação oficial. Confira o PDF da fonte antes de usar em requerimento ou recurso.

## Qual regulamento valeu em cada período

| Período | Regulamento | Situação |
| --- | --- | --- |
| 2010.1 até 2013.2 | [Resolução nº 227/2009](historico/2009-resolucao-227.md) | revogado |
| 2014.1 até 2023.2 | [Resolução nº 171/2013](historico/2013-resolucao-171.md) | revogado |
| **2024.1 até hoje** | [Resolução nº 016/2023](INDICE.md) | **em vigor** |

O ano no nome é o da aprovação. Cada um só passou a valer no período letivo indicado na tabela, e
procedimentos que já estavam em andamento podiam continuar pela regra anterior.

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

## API e página de consulta

Os mesmos textos estão em JSON, publicados pelo GitHub Pages a partir da pasta `docs/`:

- **Página de consulta:** <https://pessoa736.github.io/Regulamento-ufrn/>
- **Início da API:** <https://pessoa736.github.io/Regulamento-ufrn/api/v1/index.json>

| Endereço, depois de `/api/v1/` | O que devolve |
| --- | --- |
| `index.json` | documentos, vigência e qual é o atual |
| `{doc}/index.json` | títulos, capítulos e seções, com os artigos de cada um |
| `{doc}/artigos/{numero}.json` | um artigo, separado em caput, parágrafos, incisos e alíneas |
| `{doc}/artigos.json` | todos os artigos |
| `{doc}/anexos.json` | anexos em Markdown (menos `ect`) |
| `alteracoes.json` | antes e depois de cada mudança do regulamento atual |

`{doc}` pode ser `2023` (atual), `2013`, `2009` ou `ect`. Exemplo:

```sh
curl https://pessoa736.github.io/Regulamento-ufrn/api/v1/2023/artigos/114.json
```

Em JavaScript, de qualquer site:

```js
const base = "https://pessoa736.github.io/Regulamento-ufrn/api/v1/";
const art = await fetch(base + "2023/artigos/114.json").then(r => r.json());
console.log(art.texto);
```

São arquivos prontos, então o pedido é pelo endereço: não existe busca do tipo `?q=trancamento`. Para procurar
por palavra, baixe todos os artigos e filtre no seu programa:

```js
const todos = await fetch(base + "2023/artigos.json").then(r => r.json());
const achados = todos.filter(a => a.texto.toLowerCase().includes("trancamento"));
console.log(achados.map(a => a.rotulo));
```

A API é só leitura e não pede chave nem cadastro. Um artigo que não existe devolve 404.

Cada artigo vem com estes campos:

| Campo | O que é |
| --- | --- |
| `numero`, `rotulo` | `114` e `"Art. 114"` |
| `contexto` | título, capítulo e seção em que ele está |
| `texto` | o artigo inteiro em texto corrido |
| `dispositivos` | cada caput, parágrafo, inciso e alínea, com `tipo`, `rotulo`, `endereco`, `texto` e `nota` |
| `alterado_por` | resoluções que mudaram o artigo |
| `fonte_md` | link para o artigo neste repositório |
| `anterior`, `proximo` | números dos artigos vizinhos, ou `null` |

## Estrutura

```
regulamento/                um arquivo por título, com cabeçalho YAML
ect/regimento-interno.md    regimento da ECT (anexo da Resolução nº 029/2015-CONSUNI)
historico/                  os dois regulamentos anteriores, já revogados
INDICE.md                   gerado
ALTERACOES.md               gerado
docs/                       API em JSON e página de consulta
scripts/                    conversão, conferência e geração da API
```

Para citar um artigo, use a âncora `#art-N`, por exemplo `regulamento/12-procedimentos-academicos.md#art-215`.

## Regulamentos anteriores

Antes do atual, a graduação seguiu outros dois regulamentos, que estão na pasta `historico/`:
[Resolução nº 227/2009](historico/2009-resolucao-227.md), de 2010.1 até 2013.2, e
[Resolução nº 171/2013](historico/2013-resolucao-171.md), de 2014.1 até 2023.2. **Nenhum dos dois vale mais.**

Algumas regras que mudaram entre eles:

| Regra | 2009 | 2013 | 2023 (atual) |
| --- | --- | --- | --- |
| Aprovação direta | média 7,0 ([art. 103](historico/2009-resolucao-227.md#art-103)) | média 7,0, ou 5,0 com pelo menos 3,0 em cada unidade ([art. 105](historico/2013-resolucao-171.md#art-105)) | média 6,0 com pelo menos 4,0 em cada unidade ([art. 114](regulamento/06-avaliacao-de-aprendizagem.md#art-114)) |
| Segunda chance | avaliação final, média entre ela e a parcial ([art. 108](historico/2009-resolucao-227.md#art-108)) | reposição, no lugar da menor nota ([art. 107](historico/2013-resolucao-171.md#art-107)) | reposição, no lugar da menor nota ([art. 116](regulamento/06-avaliacao-de-aprendizagem.md#art-116)) |
| Componentes eletivos | até 240 horas ([art. 15](historico/2009-resolucao-227.md#art-15)) | até 240 horas ([art. 27](historico/2013-resolucao-171.md#art-27)) | até 20% da carga horária do curso ([art. 32](regulamento/03-cursos-de-graduacao.md#art-32)) |

## Histórico no git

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

Os regulamentos de 2009 e 2013 entraram depois, num commit só, e não fazem parte dessa linha do tempo.

As versões do regulamento atual anteriores a 2025 foram reconstruídas a partir do PDF compilado, que traz a redação antiga riscada ao
lado da nova. Não foram conferidas com as publicações originais no DOU e no Boletim de Serviço.

## Fontes

| Documento | PDF | SHA-256 do arquivo convertido |
| --- | --- | --- |
| Regulamento | [SIGAA](https://sig.ufrn.br/download/sigaa/public/regulamento_dos_cursos_de_graduacao.pdf) | `2e6b654368a063f82d92ac7896485e0c105784298af7b8d616dd3f6ecf59eecc` |
| Regimento da ECT | [ECT](https://www.ect.ufrn.br/wp-content/uploads/2024/01/regimento-interno-ECT.pdf) | `8ddd290811c4f5baddb5ac56506ea7f77696e2b657fcc4d6d84c627d9d165df3` |
| Resolução nº 227/2009 | [SIGAA](https://sig.ufrn.br/download/sigaa/public/regulamento_dos_cursos_de_graduacao_2013.pdf) | `5db2054e8ed30443f4a0a310f9190d7517c913601c4327a5aa67c5f4daa5f9bd` |
| Resolução nº 171/2013 | [SIGAA](https://sig.ufrn.br/download/sigaa/public/regulamento_dos_cursos_de_graduacao_14_03_2024.pdf) | `5c49a33b2448b0724b19ce045056753692589a0d98208f12f15273eceef89590` |

Os nomes dos dois últimos arquivos enganam: o que termina em `2013` é a resolução de 2009, e o que termina em
`14_03_2024` é a de 2013. Nenhum deles traz notas de alteração, então mudanças feitas enquanto valiam não
aparecem aqui.

PDFs obtidos em 18/12/2026. O regulamento vai até a Resolução nº 029/2025-CONSEPE, a última que o PDF
registra. O regimento da ECT é o de 2015, que em 18/12/2026 ainda era o publicado na
[página da escola](https://www.ect.ufrn.br/sobre-a-ect/).

## Esquisitices do original

Erros do PDF foram mantidos, não corrigidos:

- falta o símbolo § no novo §3º do art. 32 e no novo §2º do art. 290;
- o novo §3º do art. 32 aparece como "redação dada", mas não há redação anterior; aqui consta como incluído;
- o Anexo II escreve "IECH" uma vez, provável resto da sigla antiga do FECH;
- na Resolução nº 171/2013, o art. 191 está impresso como "Art. 181"; a âncora usa o número certo, `#art-191`;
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

Para os regulamentos antigos:

```sh
python3 scripts/converter_historico.py --r2009 r2009.pdf --r2013 r2013.pdf --conferir
```

Depois de mudar qualquer texto, refaça a API (não precisa dos PDFs):

```sh
python3 scripts/gerar_api.py
```

`verificar.py` confere se os 340 artigos do regulamento e os 41 do regimento estão presentes e em ordem,
e compara cada parágrafo com o texto extraído por outro programa.

Quando sair uma resolução nova, acrescente-a em `RESOLUCOES` e `DATAS`, em `scripts/converter.py`.

## Licença

O código (scripts e página de consulta) está sob a licença [MIT](LICENSE).

Os textos são atos oficiais e, pelo art. 8º, IV, da Lei nº 9.610/1998, não têm proteção de direito autoral.
