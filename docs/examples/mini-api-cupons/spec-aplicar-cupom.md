# Exemplo — Spec de Aplicação de Cupom

## Objetivo da Fatia

- **Issue:** `#07` (exemplo ilustrativo)
- **Resumo:** Validar e aplicar um cupom percentual em `POST /cupons/aplicar`, devolvendo o desconto em centavos ou erro explícito HTTP `422`.
- **Glossário afetado:** `Cupom`, `Desconto Aplicado`, `Cupom Expirado`.

## Regras de Negócio (EARS)

- **BR-01 (Sempre):** O sistema deve comparar `expires_at` em UTC e limitar `desconto_centavos` ao `subtotal_centavos`.
- **BR-02 (Quando — evento):** Quando receber um código ativo com `subtotal_centavos >= min_subtotal_centavos`, o sistema deve calcular o desconto percentual arredondado para baixo (em centavos inteiros) e devolver `total_centavos = subtotal_centavos - desconto_centavos`.
- **BR-03 (Se... então — exceção):** Se o código não existir, estiver expirado ou o subtotal for menor que o mínimo exigido, então o sistema deve rejeitar a requisição com HTTP `422` e código de erro específico.

## Exemplos Concretos (Gherkin)

```gherkin
# language: pt
Funcionalidade: Aplicação de cupom no checkout

  Regra: BR-02 — Desconto percentual válido

    Cenário: Cupom de 10% aplicado em pedido elegível
      Dado o cupom "BEMVINDO10" ativo (10%, mínimo 5000 centavos, válido até "2026-12-31T23:59:59Z")
      Quando aplico "BEMVINDO10" em subtotal de 10000 centavos às "2026-12-20T12:00:00Z"
      Então recebo desconto_centavos = 1000 e total_centavos = 9000

  Regra: BR-03 — Rejeição explícita

    Cenário: Cupom expirado
      Dado o cupom "NATAL2025" válido até "2025-12-25T23:59:59Z"
      Quando aplico "NATAL2025" em subtotal de 10000 centavos às "2026-12-20T12:00:00Z"
      Então recebo erro "cupom_expirado" (HTTP 422)
```

## Mudança / Delta (opcional — exemplo pós-v1 inspirado no `OpenSpec`)

- **Comportamento anterior:** cupom com `15%` sem teto permitia desconto de `R$ 150` em carrinho de `R$ 1.000`.
- **Novo comportamento:** campo opcional `max_desconto_centavos` limita o valor máximo devolvido em `desconto_centavos`.
- **Compatibilidade:** retrocompatível (`max_desconto_centavos: null` mantém o comportamento sem teto).

## Como os Exemplos Viram Teste (Gate 6)

```python
import unittest
from datetime import datetime, timezone


def aplicar_cupom(cupom: dict, subtotal_centavos: int, agora: datetime) -> dict:
    if agora > cupom["expires_at"]:
        raise ValueError("cupom_expirado")
    if subtotal_centavos < cupom["min_subtotal_centavos"]:
        raise ValueError("subtotal_abaixo_minimo")
    desconto = (subtotal_centavos * cupom["percentual"]) // 100
    teto = cupom.get("max_desconto_centavos")
    if teto is not None:
        desconto = min(desconto, teto)
    desconto = min(desconto, subtotal_centavos)
    return {"desconto_centavos": desconto, "total_centavos": subtotal_centavos - desconto}


class TestAplicarCupom(unittest.TestCase):
    def setUp(self):
        self.cupom = {
            "percentual": 10,
            "min_subtotal_centavos": 5000,
            "expires_at": datetime(2026, 12, 31, 23, 59, 59, tzinfo=timezone.utc),
        }

    def test_cupom_valido(self):  # cobre BR-02
        res = aplicar_cupom(self.cupom, 10000, datetime(2026, 12, 20, 12, 0, tzinfo=timezone.utc))
        self.assertEqual(res, {"desconto_centavos": 1000, "total_centavos": 9000})

    def test_cupom_expirado(self):  # cobre BR-03
        with self.assertRaisesRegex(ValueError, "cupom_expirado"):
            aplicar_cupom(self.cupom, 10000, datetime(2027, 1, 1, 0, 0, tzinfo=timezone.utc))

    def test_teto_max_desconto(self):  # cobre delta pós-v1
        cupom_teto = {**self.cupom, "percentual": 15, "max_desconto_centavos": 800}
        res = aplicar_cupom(cupom_teto, 10000, datetime(2026, 12, 20, 12, 0, tzinfo=timezone.utc))
        self.assertEqual(res, {"desconto_centavos": 800, "total_centavos": 9200})
```
