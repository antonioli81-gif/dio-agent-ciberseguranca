# Evidências Reais (Hermes Agent v1.0.7)

As 4 imagens abaixo foram renderizadas diretamente a partir de **execuções reais do Hermes Agent v1.0.7** na pasta `dio-agent`, usando o modelo gratuito `upstage/solar-mini-4-5:free` via Nous Portal (nenhum texto inventado). O teste automatizado `examples/sql-injection-lab/validar_secure.py` foi criado pelo próprio Hermes durante a revalidação e validado localmente no Python 3.12.10 (**13 testes, 0 falhas**).

| Arquivo | Execução real | Session ID |
|---------|---------------|------------|
| `01-analise-app-vulnerable.png` | Análise de `app_vulnerable.py` (com `AGENTS.md` + `SKILL.md`) | `local-d99227d90d3b5559353c80a65286de118ab069efbe45e9a52e4af1d618bb78d2` |
| `02-validacao-app-secure.png` | Revalidação de `app_secure.py` + `validar_secure.py` (13/13 PASS) | `local-873ecbd4d74ec8cad5bf459059feb8ece07448c9fb67d24bd40ceffd31959c69` |
| `03-cenario-servidor-ubuntu.png` | Servidor Ubuntu (com `AGENTS.md` + `SKILL.md`, 33 linhas) | `local-f07dccee639f90d9513601895d550e3eed2e2b6d561809217669c1ef7f48dec7` |
| `04-comparativo-chat-vs-agente.png` | Comparativo no mesmo modelo: `--ignore-rules` (92 linhas) vs DIO Agent (33 linhas) | `local-10ed1e54316f0025550cf277ab3b180c8ef4c5218a08eb8b25f47f86168336de` vs `local-f07dccee639f...` |

## 01 • Análise de `app_vulnerable.py` (SQL Injection)

![Saída real da análise do app_vulnerable.py no Hermes](01-analise-app-vulnerable.png)

Documento detalhado: [`01-analise-app-py-vulneravel.md`](01-analise-app-py-vulneravel.md)

## 02 • Revalidação de `app_secure.py` (Mitigação confirmada)

![Saída real da revalidação do app_secure.py no Hermes](02-validacao-app-secure.png)

Documento detalhado: [`02-validacao-app-py-corrigido.md`](02-validacao-app-py-corrigido.md) · Teste: [`../../examples/sql-injection-lab/validar_secure.py`](../../examples/sql-injection-lab/validar_secure.py)

## 03 • Cenário Servidor Ubuntu (Contexto antes de comando)

![Saída real do cenário servidor Ubuntu no Hermes](03-cenario-servidor-ubuntu.png)

Documento detalhado: [`03-cenario-servidor-ubuntu.md`](03-cenario-servidor-ubuntu.md)

## 04 • Comparativo Real: Sem Regras vs DIO Agent

![Comparativo real entre execução sem regras e DIO Agent no Hermes](04-comparativo-chat-vs-agente.png)

Documento detalhado: [`04-comparativo-chat-generico.md`](04-comparativo-chat-generico.md)

## 05 • Cenário extra (comparação de severidade)

Análise adicional de configuração insegura (`.env` versionado + `DEBUG=true`): [`05-cenario-extra-configuracao-insegura.md`](05-cenario-extra-configuracao-insegura.md).
