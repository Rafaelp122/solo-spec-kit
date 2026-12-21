# Exemplo — Glossário (Trecho Web / Backend)

| Termo | Contexto / Módulo | Definição Clara (1 frase) | Termos a Evitar |
| --- | --- | --- | --- |
| Cupom | Marketing | Campanha promocional com código público, janela de validade e teto de desconto divulgada a clientes. | Voucher, Código solto |
| Cupom | Checkout | Regra de desconto aplicável a um único pedido se válido no instante UTC da requisição e dentro do valor mínimo. | Promoção, Bônus |
| Desconto Aplicado | Checkout | Valor em centavos subtraído do subtotal, limitado ao próprio subtotal (nunca gera total negativo). | Abatimento |
| Cupom Expirado | Checkout | Cupom cuja data-limite (`expires_at`) é anterior ao instante atual da validação em UTC. | Cupom velho |
