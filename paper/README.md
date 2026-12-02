# Dimensionamento de réplicas em fatias de rede com modelos de linguagem

[Leia o artigo em PDF](main.pdf) ou [edite o original em LaTeX](main.tex). As referências ficam em [references.bib](references.bib). Os títulos das obras citadas estão no idioma da publicação.

## Compilação

Na raiz do repositório, execute `make -C paper`. A compilação usa GNU Make, pdfLaTeX, Babel, TikZ e BibTeX com o estilo numérico do abnTeX2. O resultado é `paper/main.pdf`. Os diagramas fazem parte do original em LaTeX. A compilação usa os resultados já registrados e dispensa acesso ao conjunto de dados ou aos modelos de linguagem.

## Fontes do experimento

| Material do artigo | Origem no projeto |
| --- | --- |
| Preparação das cargas e dos cenários | [Leitor dos dados](../src/dataset.py) e [construção das sequências](../src/experiment.py) |
| Cálculo do alvo, do atraso e da perda | [Modelo de capacidade](../src/capacity_model.py) |
| Previsão da carga e do risco | [Extrapolação linear](../src/forecaster.py) e [regressão do atraso](../src/kpi_predictor.py) |
| Decisão dos modelos e verificação | [Interface com os modelos](../src/llm_compiler.py), [ferramentas](../src/mcp_server.py) e [regras de validação](../src/gate.py) |
| Comparação entre controladores e cálculo das métricas | [Execução em ciclo fechado](../src/run_llm_benchmark.py), [avaliador](../src/benchmark.py) e [oráculo](../src/oracle.py) |
| Exemplo URLLC da Figura 2 | [Ambiente](../src/telemetry_env.py) e [regra de utilização](../src/baselines.py), passo 47 da rampa (índice 46 em Python) |
| Tabelas de resultados, tempos e tokens | [Resultados registrados](../results/experiment_results.json), [ensaio em 20 passos](../src/rq5_tool.py) e [relatório consolidado](../analysis_results.pdf) |
| Exemplos de inspeção e escolha por modelo | [Registros das chamadas](../results/tool_trace.json) |
| Motivação e questões de pesquisa | [Proposta de pesquisa](../papers/ufc_network.pdf) e [guia de redação](../docs/writing-the-paper.md) |

O artigo usa o comparativo consolidado com três modelos de linguagem. Os relatórios anteriores em `docs/` descrevem outras execuções. Autoria, afiliações e veículo de publicação estão pendentes.
