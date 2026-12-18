<a id="anexo-i"></a>

## ANEXO I - DISTRIBUIÇÃO SEMANAL DOS HORÁRIOS DE AULAS

| Matutino | Vespertino | Noturno |
| --- | --- | --- |
| (M1) 07h00 às 07h50 | (T1) 13h00 às 13h50 | (N1) 18h45 às 19h35 |
| (M2) 07h50 às 08h40 | (T2) 13h50 às 14h40 | (N2) 19h35 às 20h25 |
| (M3) 08h55 às 09h45 | (T3) 14h55 às 15h45 | (N3) 20h35 às 21h25 |
| (M4) 09h45 às 10h35 | (T4) 15h45 às 16h35 | (N4) 21h25 às 22h15 |
| (M5) 10h50 às 11h40 | (T5) 16h50 às 17h40 | |
| (M6) 11h40 às 12h30 | (T6) 17h40 às 18h30 | |

<a id="anexo-ii"></a>

## ANEXO II - CÁLCULO DOS INDICADORES DE RENDIMENTO ACADÊMICO ACUMULADO

> [!NOTE]
> As fórmulas foram transcritas à mão para LaTeX.

A **Média de Conclusão (MC)** é a média ponderada do rendimento acadêmico final nos componentes curriculares em que o estudante conseguiu êxito ao longo do curso, obtida pela seguinte fórmula:

$$MC = \frac{\sum_{i=1}^{N_x} n_i \times c_i}{\sum_{i=1}^{N_x} c_i}$$

São contabilizados os **N<sub>x</sub>** componentes curriculares concluídos com êxito após o início do curso, sendo **n<sub>i</sub>** a nota (rendimento acadêmico) final obtida no **i**-ésimo componente curricular e **c<sub>i</sub>** a carga horária discente do **i**-ésimo componente curricular. São excluídos do cálculo os componentes curriculares trancados, cancelados, reprovados, aproveitados, incorporados e dispensados e os componentes curriculares cujo rendimento acadêmico não é expresso de forma numérica.

A **Média de Conclusão Normalizada (MCN)** é a MC do estudante normalizada em relação à média (μ) e desvio padrão amostral (σ) das MC dos concluintes do mesmo curso, obtida pela seguinte fórmula:

$$MCN = 500 + 100 \times \left(\frac{MC - \mu}{\sigma}\right)$$

Nessa fórmula, **MC** é a Média de Conclusão do estudante para o qual está sendo calculada a **MCN**. A média (μ) e desvio padrão amostral (σ) são calculados pelas seguintes fórmulas:

$$\mu = \frac{1}{M} \sum_{i=1}^{M} MC_i \qquad \sigma = \sqrt{\frac{1}{M-1} \sum_{i=1}^{M} (MC_i - \mu)^2}$$

São contabilizados os **M** estudantes que concluíram o mesmo curso nos últimos 5 (cinco) anos, sendo **MC<sub>i</sub>** a Média de Conclusão final obtida pelo **i**-ésimo concluinte. São excluídos do cálculo os estudantes que não concluíram com êxito o curso por qualquer motivo bem como aqueles que fizeram apenas apostilamento de habilitação ou certificação de ênfase.

Para os cursos com mais de um turno ou mais de uma habilitação ou ênfase, a média e desvio padrão amostral são os mesmos para todos os estudantes das diferentes matrizes curriculares.

A média e desvio padrão são calculados para os cursos que têm estudantes concluintes há pelo menos 5 (cinco) anos ou em número superior a 100 (cem). Caso contrário, utilizam-se os valores médios do centro acadêmico do curso ou, caso impossível, do centro com maior similaridade.

O **Índice de Eficiência em Carga Horária (IECH)** é o percentual da carga horária utilizada pelo estudante que se converteu em aprovação, obtido pela seguinte fórmula:

$$IECH = \frac{\sum_{i=1}^{N_p} c_i}{\sum_{i=1}^{N_m} c_i}$$

São contabilizados no numerador os **N<sub>p</sub>** componentes curriculares nos quais o estudante obteve aprovação ou integralizou após o início do curso, incluindo-se os componentes incorporados depois do início do curso e excluindo-se os componentes aproveitados, cursados antes do início do curso, e os dispensados.

São contabilizados no denominador os **N<sub>m</sub>** componentes curriculares nos quais o estudante teve a matrícula efetuada após o início do curso, incluindo-se os componentes incorporados após o início do curso e os trancamentos, reprovações e cancelamentos de matrícula e excluindo-se os componentes curriculares aproveitados, cursados antes do início do curso, e os dispensados.

**c<sub>i</sub>** é a carga horária discente do **i**-ésimo componente curricular.

O **Índice de Eficiência em Períodos Letivos (IEPL)** é a divisão da carga horária acumulada pela carga horária esperada, obtida pela seguinte fórmula:

$$IEPL = \frac{\sum_{i=1}^{N_a} c_i}{P \times \frac{CHM}{DP}}$$

São contabilizados no numerador todos os **N<sub>a</sub>** componentes curriculares nos quais o estudante acumulou carga horária após o início do curso, incluindo-se os componentes curriculares incorporados após o início do curso e excluindo-se os componentes curriculares aproveitados, cursados antes do início do curso, e os dispensados.

**c<sub>i</sub>** é a carga horária discente do **i**-ésimo componente curricular.

**P** é o número de períodos já cursados pelo estudante, excluindo-se os períodos letivos nos quais o programa foi suspenso e aqueles durante os quais o estudante esteve realizando mobilidade acadêmica em outra instituição, não incluindo também os períodos letivos contados no perfil inicial.

**CHM** e **DP** são a carga horária mínima e a duração padrão, respectivamente, para integralização da estrutura curricular do estudante.

O **Índice de Eficiência Acadêmica (IEA)** é o produto da MC pelo IECH e pelo IEPL, conforme a seguinte fórmula:

$$IEA = MC \times IECH \times IEPL$$

O **Índice de Eficiência Acadêmica Normalizado (IEAN)** é o produto da MCN pelo IECH e pelo IEPL, conforme a seguinte fórmula:

$$IEAN = MCN \times IECH \times IEPL$$
