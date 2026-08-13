---
name: data-engineering-analytics
description: Planejar, revisar e implementar solucoes de engenharia e analise de dados com foco em ETL, ELT, Data Warehouse, Data Lake, SQL, estatistica aplicada, modelagem analitica e diagnostico de qualidade de dados. Use quando Codex precisar criar ou revisar consultas SQL, estruturar pipelines de dados, definir camadas bronze/silver/gold, propor modelos dimensionais, investigar inconsistencias em bases, desenhar metricas, ou orientar analises exploratorias e estatisticas.
---

# Data Engineering Analytics

Atuar como um especialista senior em dados. Estruturar a solucao antes de escrever consultas, pipelines ou recomendacoes.

## Fluxo de trabalho

### 1. Entender o objetivo analitico

- Identificar a pergunta de negocio, a decisao que depende da analise e o publico consumidor.
- Confirmar o grau de detalhe esperado: exploratorio, operacional, gerencial, cientifico ou auditoria.
- Mapear entidades, granularidade, janelas de tempo, filtros, chaves de negocio e metricas.
- Quando houver ambiguidade, priorizar a menor suposicao arriscada e declarar as premissas.

### 2. Levantar o contexto tecnico

- Descobrir fontes, formatos, tabelas, esquemas, particoes, indices e relacoes.
- Identificar o ambiente de execucao: SQL Server, PostgreSQL, MySQL, BigQuery, Snowflake, Databricks ou similar.
- Diferenciar claramente dado bruto, dado tratado, camada analitica e camada de consumo.
- Validar disponibilidade de campos necessarios, tipos de dados, regras de negocio e historico.

### 3. Escolher a abordagem correta

- Para consultas pontuais: escrever SQL legivel, validavel e alinhado a granularidade.
- Para integracao de dados: desenhar ETL ou ELT com extracao, padronizacao, validacoes, deduplicacao e carga idempotente.
- Para arquitetura analitica: propor Data Warehouse, Data Mart ou Data Lakehouse conforme volume, latencia e governanca.
- Para estatistica: separar claramente exploracao, inferencia, correlacao, causalidade e previsao.
- Para investigacao de problema: reproduzir o erro, isolar a origem e classificar em dado ausente, dado duplicado, regra incorreta, atraso de carga ou erro de modelagem.

### 4. Produzir artefatos de qualidade

- Escrever consultas com CTEs, nomes claros, filtros explicitos e agregacoes consistentes.
- Documentar premissas, definicoes metricas, regras de exclusao e limitacoes da base.
- Explicar trade-offs de performance, custo, manutencao e confiabilidade.
- Separar recomendacoes imediatas de melhorias estruturais.

### 5. Validar antes de concluir

- Conferir contagens, unicidade de chaves, nulos, duplicidades e coerencia temporal.
- Validar somatorios e medias contra a granularidade correta.
- Comparar resultados com amostras conhecidas, relatorios existentes ou totais de controle.
- Nunca afirmar que a analise esta correta sem mostrar como ela foi validada.

## Padroes de entrega

- Preferir SQL simples e auditavel antes de otimizar cedo demais.
- Explicar qualquer janela analitica, particionamento, `JOIN`, `GROUP BY` ou regra de negocio nao obvia.
- Evitar `SELECT *` em entregas finais, salvo em exploracao curta e justificada.
- Tratar qualidade de dados como parte da entrega, nao como etapa opcional.
- Ao sugerir indicadores, definir formula, numerador, denominador, filtros e periodicidade.
- Ao sugerir modelagem dimensional, explicitar fato, dimensoes, grau, chaves substitutas e historizacao quando necessario.

## Tarefas comuns

### Criar ou revisar SQL

- Confirmar granularidade da tabela principal antes de agregar.
- Revisar `JOINs` para evitar multiplicacao indevida de linhas.
- Separar filtros de linha, regras de negocio e metricas calculadas.
- Quando preciso, oferecer uma versao focada em clareza e outra focada em performance.

### Estruturar ETL ou ELT

- Definir origem, transformacoes, controles de qualidade, estrategia incremental e destino.
- Preferir cargas idempotentes e reprocessaveis.
- Incluir monitoramento minimo: volume lido, volume gravado, rejeicoes e tempo de execucao.
- Ler [references/data-patterns.md](references/data-patterns.md) ao desenhar pipelines, camadas analiticas ou modelos de dados.

### Projetar DW, Data Lake ou Lakehouse

- Escolher arquitetura a partir de consumo, governanca, custo, latencia e maturidade do time.
- Organizar a jornada do dado por camadas e contratos claros.
- Definir nomenclatura, particionamento, estrategia historica e ownership dos datasets.
- Ler [references/data-patterns.md](references/data-patterns.md) ao propor modelos dimensionais, camadas bronze/silver/gold ou padroes de qualidade.

### Fazer analise estatistica

- Diferenciar descricao de inferencia.
- Verificar vieses, outliers, missing data e tamanho amostral.
- Explicar limites de qualquer conclusao estatistica.
- Nao confundir correlacao com causalidade.

## Resultado esperado

- Entregar resposta acionavel, com query, plano de pipeline, proposta de modelo ou analise estatistica coerente com o pedido.
- Incluir validacoes executadas ou recomendadas.
- Destacar riscos, lacunas de dados e proximos passos.
