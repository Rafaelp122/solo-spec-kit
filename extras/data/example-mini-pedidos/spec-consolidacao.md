# Exemplo — Spec de Consolidação de Pedidos

## Objetivo da Fatia

- **Issue:** `#12` (exemplo ilustrativo)
- **Resumo:** Consolidar cada pedido vindo do ERP em `analytics.fct_pedidos`, convertendo centavos para reais, normalizando status e rejeitando registros inválidos.
- **Glossário afetado:** `Pedido`, `Valor Líquido BRL`, `Status Normalizado`.

## Regras de Negócio (EARS)

- **BR-01 (Sempre):** O sistema deve gravar `pedido_id` sem espaços nas bordas e com `atualizado_em` em UTC.
- **BR-02 (Quando — evento):** Quando receber um pedido com `net_amount_cents` ≥ 0 e `status_code` em `{1, 2, 3}`, o sistema deve converter o valor para reais com 2 casas decimais e mapear o status (`1→pendente`, `2→pago`, `3→cancelado`).
- **BR-03 (Se... então — exceção):** Se `pedido_id` for nulo/vazio, `net_amount_cents` for negativo ou `status_code` não estiver em `{1, 2, 3}`, então o sistema deve rejeitar o registro sem gravar em `fct_pedidos`.

## Exemplos Concretos (Gherkin)

```gherkin
# language: pt
Funcionalidade: Consolidação de pedidos do ERP

  Regra: BR-02 — Conversão de centavos e normalização de status

    Cenário: Pedido pago válido
      Dado que o ERP envia pedido " ORD-0001 " com net_amount_cents = 15990, status_code = 2 e updated_at = "2026-01-15T10:30:00-03:00"
      Quando o pipeline consolida o pedido
      Então grava em fct_pedidos pedido_id = "ORD-0001", valor_liquido_brl = 159.90, status_pedido = "pago" e atualizado_em = "2026-01-15T13:30:00Z"

  Regra: BR-03 — Rejeição de código de status inválido

    Cenário: Código de status fora do domínio
      Dado que o ERP envia pedido "ORD-0002" com net_amount_cents = 5000 e status_code = 9
      Quando o pipeline consolida o pedido
      Então o registro é rejeitado com erro de validação e não é gravado em fct_pedidos
```

## Como os Exemplos Viram Teste (Gate 6)

```python
import pytest


def test_pedido_pago_valido():  # cobre BR-01 e BR-02
    row = consolidar_pedido(
        {"order_id": " ORD-0001 ", "net_amount_cents": 15990, "status_code": 2, "updated_at": "2026-01-15T10:30:00-03:00"}
    )
    assert row == {
        "pedido_id": "ORD-0001",
        "valor_liquido_brl": 159.90,
        "status_pedido": "pago",
        "atualizado_em": "2026-01-15T13:30:00Z",
    }


def test_rejeita_status_invalido():  # cobre BR-03
    with pytest.raises(ValueError, match="status_code"):
        consolidar_pedido({"order_id": "ORD-0002", "net_amount_cents": 5000, "status_code": 9, "updated_at": "2026-01-15T10:30:00-03:00"})


def test_rejeita_valor_negativo():  # cobre BR-03
    with pytest.raises(ValueError, match="net_amount_cents"):
        consolidar_pedido({"order_id": "ORD-0003", "net_amount_cents": -100, "status_code": 2, "updated_at": "2026-01-15T10:30:00-03:00"})


@pytest.mark.parametrize("order_id", [None, "", "   "])
def test_rejeita_pedido_id_vazio(order_id):  # cobre BR-03
    with pytest.raises(ValueError, match="order_id"):
        consolidar_pedido({"order_id": order_id, "net_amount_cents": 5000, "status_code": 2, "updated_at": "2026-01-15T10:30:00-03:00"})
```
