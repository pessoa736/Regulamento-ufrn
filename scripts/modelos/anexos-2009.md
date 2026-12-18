<a id="anexo-i"></a>

## Anexo I - DISTRIBUIÇÃO SEMANAL DOS HORÁRIOS DE AULAS

| Matutino | Vespertino | Noturno |
| --- | --- | --- |
| (M1) 07h00 às 07h50 | (T1) 13h00 às 13h50 | (N1) 18h45 às 19h35 |
| (M2) 07h50 às 08h40 | (T2) 13h50 às 14h40 | (N2) 19h35 às 20h25 |
| (M3) 08h55 às 09h45 | (T3) 14h55 às 15h45 | (N3) 20h35 às 21h25 |
| (M4) 09h45 às 10h35 | (T4) 15h45 às 16h35 | (N4) 21h25 às 22h15 |
| (M5) 10h50 às 11h40 | (T5) 16h50 às 17h40 | |
| (M6) 11h40 às 12h30 | (T6) 17h40 às 18h30 | |

<a id="anexo-ii"></a>

## Anexo II - CÁLCULO DA MÉDIA PARCIAL

> [!NOTE]
> As fórmulas foram transcritas à mão para LaTeX.

A) Para turmas divididas em três unidades conforme o caput do Artigo 94.

$$MP = \frac{(A1 \times 4) + (A2 \times 5) + (A3 \times 6)}{15}$$

Nessa fórmula, **MP** é a média parcial; **A1** é o rendimento escolar da primeira unidade; **A2** é o rendimento escolar da segunda unidade e **A3** é o rendimento escolar da terceira unidade.

B) Para turmas divididas em duas unidades conforme o § 1º do Artigo 94.

$$MP = \frac{(A1 \times 5) + (A2 \times 6)}{11}$$

Nessa fórmula, **MP** é a média parcial; **A1** é o rendimento escolar da primeira unidade e **A2** é o rendimento escolar da segunda unidade.

C) Para turmas sem divisão em unidades conforme o § 1º do Artigo 94.

$$MP = A1$$

Nessa fórmula, **MP** é a média parcial e **A1** é o rendimento escolar único.

<a id="anexo-iii"></a>

## Anexo III - CÁLCULO DOS INDICADORES DE RENDIMENTO ACADÊMICO ACUMULADO

> [!NOTE]
> As fórmulas foram transcritas à mão para LaTeX.

A **Média de Conclusão (MC)** é a média ponderada do rendimento escolar final nos componentes curriculares em que conseguiu êxito ao longo do curso, obtida pela seguinte fórmula:

$$MC = \frac{\sum_{i=1}^{N_x} n_i \times c_i}{\sum_{i=1}^{N_x} c_i}$$

Nessa fórmula, são contabilizados todos os **Nx** componentes curriculares concluídos com êxito, incluindo os aproveitamentos, onde **n<sub>i</sub>** é a nota (rendimento escolar) final obtida no **i**-ésimo componente curricular e **c<sub>i</sub>** é a carga horária discente do **i**-ésimo componente curricular. São excluídos do cálculo os componentes curriculares trancados, cancelados, reprovados e dispensados, as atividades complementares e os componentes curriculares cujo rendimento escolar não é expresso de forma numérica.

A **Média de Conclusão Normalizada (MCN)** é a MC do aluno normalizada em relação à média (μ) e desvio padrão amostral (σ) das MCs dos concluintes da mesma modalidade do curso, obtida pela seguinte fórmula:

$$MCN = 500 + 100 \times \frac{MC - \mu}{\sigma}$$

Nessa fórmula, **MC** é a Média de Conclusão do aluno para o qual está sendo calculada a **MCN**. A média (μ) e desvio padrão amostral (σ) são calculados pela seguinte fórmula:

$$\mu = \frac{1}{M} \sum_{i=1}^{M} MC_i \qquad \sigma = \sqrt{\frac{1}{M-1} \sum_{i=1}^{M} (MC_i - \mu)^2}$$

Nessas fórmulas, são contabilizados todos os **M** alunos que concluíram o mesmo curso/modalidade nos últimos 05 (cinco) anos, onde **MC<sub>i</sub>** é a Média de Conclusão final obtida pelo **i**-ésimo concluinte. São excluídos do cálculo os alunos que não concluíram com êxito o curso por qualquer motivo bem como aqueles que fizeram apenas apostilamento de habilitação ou certificação de ênfase.

O **Índice de Rendimento Acadêmico (IRA)** é a média ponderada do rendimento escolar final obtido pelo aluno em todos os componentes curriculares que concluiu ao longo do curso, obtida pela seguinte fórmula:

$$IRA = \frac{\sum_{i=1}^{N} n_i \times c_i}{\sum_{i=1}^{N} c_i}$$

Nessa fórmula, são contabilizados todos os **N** componentes curriculares concluídos, seja com aprovação ou com reprovação por nota ou frequência, onde **n<sub>i</sub>** é a nota (rendimento escolar) final obtida no **i**-ésimo componente curricular e **c<sub>i</sub>** é a carga horária discente do **i**-ésimo componente curricular. São excluídos do cálculo os componentes curriculares trancados, cancelados e dispensados, as atividades complementares e os componentes curriculares cujo rendimento escolar não é expresso de forma numérica.

O **Índice de Eficiência em Carga Horária (IECH)** é o percentual da carga horária utilizada pelo aluno que se converteu em aprovação, obtido pela seguinte fórmula:

$$IECH = \frac{\sum_{i=1}^{N_p} c_i}{\sum_{i=1}^{N_m} c_i}$$

Nessa fórmula, são contabilizados no numerador todos os **Np** componentes curriculares em que o aluno obteve aprovação, excluindo-se os componentes curriculares trancados, cancelados, reprovados, aproveitados e dispensados, as atividades complementares, as atividades individuais e as atividades de orientação individual. São contabilizados no denominador todos os **Nm** componentes curriculares em que o aluno se matriculou, incluindo os trancamentos, reprovações e cancelamentos de matrícula e excluindo-se os componentes curriculares aproveitados e dispensados, as atividades complementares, as atividades individuais e as atividades de orientação individual. **c<sub>i</sub>** é a carga horária discente do **i**-ésimo componente curricular.

O **Índice de Eficiência em Períodos Letivos (IEPL)** é divisão da carga horária acumulada pela carga horária esperada, obtida pela seguinte fórmula:

$$IEPL = \frac{\sum_{i=1}^{N_a} c_i}{P \times \frac{CHM}{PM}}$$

Nessa fórmula, são contabilizados todos os **Na** componentes curriculares em que o aluno acumulou carga horária depois que ingressou no curso de graduação, excluindo-se os componentes curriculares aproveitados. **c<sub>i</sub>** é a carga horária discente do **i**-ésimo componente curricular. P é o número de períodos já cursados pelo aluno. CHM e PM são a carga horária mínima e o prazo médio, respectivamente, para integralização da estrutura curricular do aluno.

O **Índice de Eficiência Acadêmica (IEA)** é o produto da MC pelo IECH e pelo IEPL, conforme a seguinte fórmula:

$$IEA = MC \times IECH \times IEPL$$

O **Índice de Eficiência Acadêmica Normalizado (IEAN)** é o produto da MCN pelo IECH e pelo IEPL, conforme a seguinte fórmula:

$$IEAN = MCN \times IECH \times IEPL$$
