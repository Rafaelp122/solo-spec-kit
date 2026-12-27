# Módulos Opcionais (`extras/`)

Estes módulos ficam fora do núcleo padrão para manter projetos de **Web/Backend, Fullstack, CLI e Bibliotecas** leves desde o primeiro commit — **sem** precisar rodar scripts destrutivos de poda.

Quando o seu projeto precisar de algum deles, copie de forma **aditiva** (nenhum arquivo existente é sobrescrito):

| Módulo | Quando ativar | Comando com `just` | Sem `just` |
| --- | --- | --- | --- |
| **`data/`** | Pipelines ETL/ELT, Data Warehouse, BI ou contratos `ODCS v3.2.0` (`bus-matrix.md`, `_templates/sttm-template.csv`, `_templates/data-contract-template.yaml` + referência `data-contract.md` na skill) | `just add-data` | `python3 scripts/solo_kit.py add-data` |
| **`discovery/`** | Cliente ou usuários externos (roteiro de entrevista e observação de 45 min) | `just add-discovery` | `python3 scripts/solo_kit.py add-discovery` |
| **`dmn/`** | Regras combinatórias densas (preço, imposto, elegibilidade, comissão, alçadas) | `just add-dmn` | `python3 scripts/solo_kit.py add-dmn` |

*(Dica: passe `--dry-run` em qualquer `add-*` para simular antes de copiar.)*

## Exemplo de Dados / BI

- [`data/example-mini-pedidos/README.md`](./data/example-mini-pedidos/README.md) — percurso completo (`fct_pedidos`) conectado a `bus-matrix.md`, `sttm-template.csv` e `data-contract-template.yaml`.

## Limpando seu projeto depois de criar

Depois de ativar os módulos que precisar (ou se não usar nenhum), remova os artefatos exclusivos do template (`extras/`, `docs/examples/`, `referencias/`, `CHANGELOG.md`, `CONTRIBUTING.md` e `.github/scripts/check_wiki.py`) e substitua o `README.md` pelo do seu projeto:

```bash
just clean-template           # dry-run: mostra o que seria removido
just clean-template --apply   # remove com segurança (mantém just test e just check verdes)
```
