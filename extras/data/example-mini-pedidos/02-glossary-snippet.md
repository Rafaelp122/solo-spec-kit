# Exemplo — Glossário (Trecho)

| Termo | Contexto / Módulo | Definição Clara (1 frase) | Termos a Evitar |
| --- | --- | --- | --- |
| Pedido | Comercial | Intenção de compra registrada pelo cliente antes da confirmação de pagamento. | Venda, Fatura, Ordem |
| Pedido | Financeiro / Analytics (`fct_pedidos`) | Registro consolidado vindo do ERP com valor líquido em BRL e status normalizado (`pendente`, `pago`, `cancelado`). | Carrinho, Orçamento |
| Valor Líquido BRL | Analytics (`fct_pedidos`) | Valor total do pedido em reais após descontos e impostos, nunca negativo. | Total bruto, Faturamento |
| Status Normalizado | Analytics (`fct_pedidos`) | Código de situação convertido do ERP (`1→pendente`, `2→pago`, `3→cancelado`). | Estado bruto, Flag |
