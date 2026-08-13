# Data Patterns

## Quando usar este arquivo

Ler este arquivo ao projetar pipelines ETL ou ELT, arquitetura analitica, modelos dimensionais, camadas de Data Lake ou criterios de qualidade de dados.

## ETL e ELT

- Preferir ETL quando a transformacao sensivel precisa ocorrer antes da carga analitica.
- Preferir ELT quando o motor analitico suporta bem transformacoes em escala e auditoria posterior.
- Projetar cargas incrementais sempre que houver chave tecnica, coluna de atualizacao ou janela confiavel de captura.
- Tratar idempotencia como requisito padrao.
- Separar falhas tecnicas de falhas de qualidade de dados.

## Controles minimos de qualidade

- Contagem de linhas na origem e no destino.
- Verificacao de chaves nulas.
- Verificacao de duplicidades na chave esperada.
- Faixa de datas valida.
- Dominios validos para campos categóricos criticos.
- Totais de reconciliacao quando houver sistema de referencia.

## Bronze, Silver, Gold

- Bronze: dado bruto, com o minimo de interferencia e foco em rastreabilidade.
- Silver: dado limpo, padronizado, enriquecido e pronto para integracao.
- Gold: dado curado para consumo analitico, com metricas e regras de negocio estabilizadas.

## Modelagem dimensional

- Definir primeiro o processo de negocio a ser medido.
- Explicitar o grao da tabela fato em uma frase.
- Modelar dimensoes descritivas para filtrar, agrupar e contextualizar fatos.
- Usar chaves substitutas quando necessario para historizacao e integracao.
- Considerar SCD quando atributos dimensionais mudam ao longo do tempo e isso afeta leitura historica.

## Boas praticas de SQL analitico

- Comecar pela granularidade correta.
- Usar CTEs para separar etapas logicas.
- Nomear colunas calculadas com clareza.
- Evitar misturar regras de negocio e formatacao visual.
- Validar agregacoes com consultas de controle.

## Estatistica aplicada

- Descrever populacao, amostra e unidade de analise.
- Tratar outliers conscientemente, nunca por remocao automatica sem justificativa.
- Explicar suposicoes de testes estatisticos usados.
- Em analises exploratorias, mostrar distribuicoes, concentracao e sazonalidade antes de concluir.
