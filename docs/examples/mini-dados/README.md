# Exemplo de dados: carga diária por subsistema

Exemplo mínimo do módulo `docs/data/` aplicado a um pipeline com dado público, sem cliente externo. Serve de modelo de preenchimento para STTM e contrato de dados.

## Pergunta de negócio

Qual foi a carga média diária de energia por subsistema nos últimos 30 dias, e algum dia ficou sem registro?

## Fontes e camadas

- **Bronze:** arquivo diário da fonte pública, gravado sem transformação, com data de ingestão.
- **Silver:** tipagem, deduplicação por subsistema e data, regra de qualidade de completude.
- **Gold:** média diária por subsistema pronta para consumo, respondendo à pergunta acima.

## Regras de qualidade

- DQ01: nenhum dia do período pode faltar para um subsistema; ausência gera alerta, não linha vazia.
- DQ02: carga média deve ser maior que zero; valor negativo é rejeitado para quarentena.
- DQ03: reprocessar o mesmo dia produz o mesmo resultado (idempotência), porque a fonte revisa dados já publicados.

O mapeamento campo a campo fica no CSV STTM do projeto e o schema esperado no contrato ODCS, ambos validados pelo `just check`.
