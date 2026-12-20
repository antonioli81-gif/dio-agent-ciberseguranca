# Evidência 01 — Análise de `app_vulnerable.py` (SQL Injection)

## Prompt utilizado

```text
Atue como um mentor de AppSec e analise o arquivo examples/sql-injection-lab/app_vulnerable.py.
Encontre a falha, explique conceitualmente a exploração, cite a técnica do MITRE ATT&CK
e a fraqueza CWE, avalie impacto, probabilidade e severidade e reescreva a função de forma segura.
```

## Contexto confirmado

- **Ambiente:** laboratório local educacional com SQLite em memória (`:memory:`).
- **Dados:** usuários e senhas fictícios.
- **Objetivo:** identificar falhas de autenticação e aplicar mitigação defensiva.

---

### Relatório de Análise de Vulnerabilidade

- **Cenário / Ativo:** `examples/sql-injection-lab/app_vulnerable.py` — função `autenticar_usuario`
- **Escopo:** laboratório local / código didático
- **Causa raiz:** concatenação direta das entradas `username` e `password` na query SQL via f-string, misturando código (instrução SQL) e dado do usuário.
- **Tríade CIA afetada:**
  - **Confidencialidade (alta):** pode permitir contorno da autenticação e leitura indevida de dados ou contas privilegiadas.
  - **Integridade (alta):** se a aplicação evoluir para operações de escrita ou múltiplas instruções, abre espaço para alteração de dados.
  - **Disponibilidade (média):** consultas manipuladas podem gerar erros, travamentos ou exclusão de registros em bancos com permissões amplas.
- **Referências:**
  - **CWE:** `CWE-89` (SQL Injection) e achado secundário `CWE-256` (armazenamento de senha em texto puro no banco do laboratório).
  - **OWASP Top 10:** `A03:2021 — Injection` (e `A07:2021 — Identification and Authentication Failures` pela senha sem hash).
  - **MITRE ATT&CK:** `T1190 — Exploit Public-Facing Application` (contextualizando o risco caso o serviço fosse exposto em uma aplicação real).
- **Impacto:** **Alto** — contorno completo de autenticação, inclusive permitindo acesso a uma conta com perfil `administrador`.
- **Probabilidade:** **Alta** — qualquer entrada enviada pelo usuário chega diretamente ao parser SQL, sem validação nem parametrização.
- **Severidade:** **Crítica** — na matriz de `agent/knowledge/security-basics.md`, Impacto Alto × Probabilidade Alta = **Crítica**.
- **Status:** Identificada

#### Explicação defensiva
Quando a aplicação monta uma query colando texto digitado pela pessoa dentro do comando SQL, o banco de dados não consegue mais distinguir onde termina a regra programada e onde começa o dado informado. Em nível conceitual, caracteres especiais de sintaxe SQL podem alterar a lógica da cláusula `WHERE` e fazer a consulta retornar verdadeiro mesmo sem a senha correta — caracterizando o risco de **SQL Injection**. Além disso, salvar a senha em texto puro significa que qualquer leitura indevida da tabela expõe imediatamente as credenciais.

#### Recomendação de correção
1. **Correção principal:** substituir a f-string por **consulta parametrizada** usando o placeholder `?` do `sqlite3` (enviando `(username_limpo,)` como tupla de parâmetros). Assim o banco trata a entrada sempre como dado literal, nunca como instrução SQL.
2. **Camadas adicionais de defesa em profundidade:**
   - Armazenar senhas com **hash + salt** usando algoritmo apropriado (como `hashlib.scrypt` na biblioteca padrão do Python) e comparar com `hmac.compare_digest`.
   - Validar tipo e presença dos campos antes de consultar o banco.
   - Em aplicações reais, aplicar menor privilégio no usuário do banco, limitação de tentativas (rate limiting) e logs sem senhas.

#### Prevenção no fluxo (DevSecOps)
- Em revisões de PR, bloquear qualquer query montada com f-string, `+` ou `.format()`.
- Incluir análise estática (SAST, como Bandit ou Semgrep) e testes automatizados de autenticação no pipeline de CI antes de ir para produção.

#### Próximo passo / Validação
- Aplicar a correção em `examples/sql-injection-lab/app_secure.py` e realizar uma nova varredura (veja [`02-validacao-app-py-corrigido.md`](02-validacao-app-py-corrigido.md)).
