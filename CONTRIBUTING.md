# Como Contribuir

Obrigado pelo interesse em melhorar o `solo-spec-kit`! Este repositório prioriza **simplicidade e baixo atrito** para projetos solo — antes de propor algo novo, confira os *Non-Goals* no [`README.md`](./README.md).

## Diretrizes Rápidas

1. **Anti-burocracia:** não adicione rituais de equipe, múltiplas personas de IA, frameworks de framework ou dependências Python externas para o núcleo (`scripts/` e `tests/` usam apenas `stdlib`).
2. **Módulos especializados vão para `extras/`:** qualquer template específico de domínio entra como extra opt-in, nunca inflando o núcleo padrão.
3. **Docs vivas no mesmo PR:** ao mudar comando, template ou regra, atualize documentação e testes no mesmo *Pull Request*.

## Verificação Local (zero `pip install`)

Com `just` (ou diretamente via `python3`):

```bash
just test    # python3 -m unittest discover -s tests -v
just check   # python3 scripts/solo_kit.py check
```

## Abrindo Issues e PRs

- Use os formulários em `.github/ISSUE_TEMPLATE/` (`vertical-slice.yml`, `spike.yml` ou `bug.yml`).
- Em PRs, preencha o checklist curto em `.github/PULL_REQUEST_TEMPLATE.md` e explique **qual problema real** a mudança resolve (idealmente com evidência).
