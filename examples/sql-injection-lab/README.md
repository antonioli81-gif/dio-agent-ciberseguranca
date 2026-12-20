# Laboratório de SQL Injection (Antes e Depois)

> ⚠️ **Uso estritamente educacional.** Todo o código deste diretório roda localmente com um banco SQLite em memória (`:memory:`) e usuários fictícios. Nunca teste técnicas de exploração fora de ambientes próprios e autorizados.

Este laboratório reproduz a etapa prática do desafio:

1. **`app_vulnerable.py`** (correspondente ao `app.py` inicial do desafio): função `autenticar_usuario` monta a query SQL concatenando diretamente `username` e `password` via f-string (falha **CWE-89 — SQL Injection**).
2. **`app_secure.py`**: versão corrigida usando **consulta parametrizada** (`?`), validação básica de entrada e **hash de senha com salt** (`hashlib.scrypt` + comparação em tempo constante com `hmac.compare_digest`).

## Como reproduzir o teste

Na raiz do repositório `dio-agent`, abra o terminal do seu harness (ex.: Hermes no VS Code) e execute:

```bash
python examples/sql-injection-lab/app_vulnerable.py
```

Depois, compare com a versão corrigida:

```bash
python examples/sql-injection-lab/app_secure.py
```

> Em sistemas onde o comando é `python3`, substitua `python` por `python3`.

## Prompts para testar no DIO Agent

### 1. Varredura inicial (versão vulnerável)

```text
Atue como um mentor de AppSec e analise o arquivo examples/sql-injection-lab/app_vulnerable.py.
Encontre a falha, explique conceitualmente a exploração, cite a técnica do MITRE ATT&CK
e a fraqueza CWE, avalie impacto, probabilidade e severidade e reescreva a função de forma segura.
```

### 2. Revalidação (versão corrigida)

```text
Faça uma nova varredura em examples/sql-injection-lab/app_secure.py e confirme se o
SQL Injection foi mitigado. Se ainda houver pontos de melhoria para produção, liste-os
em ordem de prioridade.
```

As análises registradas seguindo o formato padronizado da skill `vulnerability-analysis` estão em [`docs/evidencias/`](../../docs/evidencias/).
