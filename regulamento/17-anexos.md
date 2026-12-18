---
titulo: "Anexos I e II"
tipo: "Regulamento"
numero: "016/2023-CONSEPE"
data: 2023-07-04
ementa: "Atualiza o Regulamento dos Cursos de Graduação da Universidade Federal do Rio Grande do Norte - UFRN."
publicacao: "DOU nº 200, de 20/10/2023"
situacao: "Em vigor"
vigencia: "desde 2024.1"
fonte: "https://sig.ufrn.br/download/sigaa/public/regulamento_dos_cursos_de_graduacao.pdf"
sha256_pdf: "2e6b654368a063f82d92ac7896485e0c105784298af7b8d616dd3f6ecf59eecc"
---
# ANEXOS

<a id="anexo-i"></a>

## ANEXO I - DISTRIBUIÇÃO SEMANAL DOS HORÁRIOS DE AULAS

| Matutino | Vespertino | Noturno |
| --- | --- | --- |
| (M1) 07h00 às 07h50 | (T1) 13h00 às 13h50 | (N1) 18h40 às 19h30 |
| (M2) 07h50 às 08h40 | (T2) 13h50 às 14h40 | (N2) 19h30 às 20h20 |
| (M3) 08h50 às 09h40 | (T3) 14h50 às 15h40 | (N3) 20h30 às 21h20 |
| (M4) 09h40 às 10h30 | (T4) 15h40 às 16h30 | (N4) 21h20 às 22h10 |
| (M5) 10h40 às 11h30 | (T5) 16h40 às 17h30 | |
| (M6) 11h30 às 12h20 | (T6) 17h30 às 18h20 | |

<a id="anexo-ii"></a>

## ANEXO II - CÁLCULO DOS INDICADORES DE RENDIMENTO ACADÊMICO ACUMULADO

> [!NOTE]
> No PDF as fórmulas são imagens; aqui foram transcritas à mão para LaTeX. A do desvio padrão (σ)
> aparece cortada na página, mas a imagem embutida no PDF está completa e termina em "(MCi − μ)2", em que
> o 2 é o expoente.

A **Média de Conclusão (MC)** é a média ponderada do rendimento acadêmico final nos componentes curriculares em que o estudante conseguiu êxito ao longo do curso, obtida pela seguinte fórmula:

$$MC = \frac{\sum_{i=1}^{N_x} n_i \times c_i}{\sum_{i=1}^{N_x} c_i}$$

São contabilizados os **N<sub>x</sub>** componentes curriculares concluídos com êxito após o início do curso, sendo: **n<sub>i</sub>** a nota (rendimento acadêmico) final obtida no **i**-ésimo componente curricular e **c<sub>i</sub>** a carga horária estudante do **i**-ésimo componente curricular. São excluídos do cálculo os componentes curriculares trancados, cancelados, reprovados, aproveitados, incorporados e dispensados e os componentes curriculares cujo rendimento acadêmico não é expresso de forma numérica.

A **Média de Conclusão Normalizada (MCN)** é a MC do estudante normalizada em relação à média (μ) e desvio padrão amostral (σ) das MC dos concluintes do mesmo curso, obtida pela seguinte fórmula:

$$MCN = 500 + 100 \times \left(\frac{MC - \mu}{\sigma}\right)$$

Nessa fórmula, **MC** é a Média de Conclusão do estudante para o qual está sendo calculada a MCN. A média (μ) e desvio padrão amostral (σ) são calculados pelas seguintes fórmulas:

$$\mu = \frac{1}{M} \sum_{i=1}^{M} MC_i \qquad \sigma = \sqrt{\frac{1}{M-1} \sum_{i=1}^{M} (MC_i - \mu)^2}$$

São contabilizados os M estudantes que concluíram o mesmo curso nos últimos 5 (cinco) anos, sendo MCi a Média de Conclusão final obtida pelo i-ésimo concluinte. São excluídos do cálculo os estudantes que não concluíram com êxito o curso por qualquer motivo bem como aqueles que fizeram apenas apostilamento de habilitação ou certificação de ênfase. Para os cursos com mais de um turno ou mais de uma habilitação ou ênfase, a média e desvio padrão amostral são os mesmos para todos os estudantes das diferentes matrizes curriculares. A média e desvio padrão são calculados para os cursos que têm estudantes concluintes há pelo menos 5 (cinco) anos ou em número superior a 100 (cem). Caso contrário, utilizam-se os valores médios do centro acadêmico do curso ou, caso impossível, do centro com maior similaridade.

O **Índice de Eficiência Acadêmica (IEA)** é o produto da MC pelo fator de eficiência em carga horária (FECH) e pelo fator de eficiência em períodos letivos (FEPL), conforme a seguinte fórmula:

$$IEA = MC \times FECH \times FEPL$$

O **Índice de Eficiência Acadêmica Normalizado (IEAN)** é o produto da MCN pelo IECH e pelo FEPL, conforme a seguinte fórmula:

$$IEAN = MCN \times FECH \times FEPL$$

O **Fator de Eficiência em Carga Horária (FECH)** é o percentual da carga horária utilizada pelo estudante que se converteu em aprovação, obtido pela seguinte fórmula:

$$FECH = \frac{\sum_{i=1}^{N_p} C_i}{\sum_{i=1}^{N_m} C_i}$$

São contabilizados no numerador os **N<sub>p</sub>** componentes curriculares nos quais o estudante obteve aprovação ou integralizou após o início do curso, incluindo-se os componentes incorporados depois do início do curso e excluindo-se os componentes aproveitados, cursados antes do início do curso, e os dispensados.

São contabilizados no denominador os **N<sub>m</sub>** componentes curriculares nos quais o estudante teve a matrícula efetuada após o início do curso, incluindo-se os componentes incorporados após o início do curso e os trancamentos, reprovações e cancelamentos de matrícula e excluindo-se os componentes curriculares aproveitados, cursados antes do início do curso, e os dispensados.

**C<sub>i</sub>** é a carga horária do estudante do **i**-ésimo componente curricular.

O **Fator de Eficiência em Períodos Letivos (FEPL)** é a divisão da carga horária acumulada pela carga horária prevista, obtida pela seguinte fórmula:

$$FEPL = \frac{\sum_{i=1}^{N_a} C_i}{P \times \frac{CHM}{DP}}$$

São contabilizados no numerador todos os **N<sub>a</sub>** componentes curriculares nos quais o estudante acumulou carga horária após o início do curso, incluindo-se os componentes curriculares incorporados após o início do curso e excluindo-se os componentes curriculares aproveitados, cursados antes do início do curso, e os dispensados.

**C<sub>i</sub>** é a carga horária estudante do **i**-ésimo componente curricular.

**P** é o número de períodos já cursados pelo estudante, excluindo-se os períodos letivos nos quais o programa foi suspenso e aqueles durante os quais o estudante esteve realizando mobilidade acadêmica em outra instituição, não incluindo também os períodos letivos contados no perfil inicial.

**CHM e DP** são a carga horária mínima e a duração padrão, respectivamente, para integralização da estrutura curricular do estudante.
