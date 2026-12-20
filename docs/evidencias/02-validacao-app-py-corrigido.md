# Evidência 02 — Revalidação de `app_secure.py` (SQL Injection Mitigado)

## Prompt utilizado

```text
Faça uma nova varredura em examples/sql-injection-lab/app_secure.py e confirme se o
SQL Injection foi mitigado. Se ainda houver pontos de melhoria para produção, liste-os
em ordem de prioridade.
```

---

### Relatório de Análise de Vulnerabilidade

- **Cenário / Ativo:** `examples/sql-injection-lab/app_secure.py` — função `autenticar_usuario`
- **Escopo:** laboratório local / revalidação pós-correção
- **Causa raiz anterior:** concatenação direta de entrada do usuário na query SQL (`CWE-89`) e armazenamento de senha em texto puro (`CWE-256`).
- **Tríade CIA afetada:** risco residual reduzido nos pilares de Confidencialidade e Integridade para a autenticação local.
- **Referências:** `CWE-89` (**mitigada**), `CWE-256` (**mitigada** com `scrypt` + salt).
- **Impacto:** **Médio** (residual — se o login fosse exposto na web sem controles adicionais de sessão e taxa de tentativas, ainda haveria risco operacional).
- **Probabilidade:** **Baixa** (residual — a consulta parametrizada impede que entradas alterem a estrutura da query SQL).
- **Severidade:** **Baixa** — na matriz de `agent/knowledge/security-basics.md`, Impacto Médio × Probabilidade Baixa = **Baixa**.
- **Status:** Mitigada

#### Explicação defensiva
A nova varredura confirma que o ponto crítico de **SQL Injection** foi eliminado:

- A query agora é estática: `SELECT id, username, password_salt, password_hash, perfil FROM usuarios WHERE username = ?`.
- O valor de `username_limpo` é passado separadamente em `(username_limpo,)`, garantindo que o driver SQLite trate a entrada apenas como dado.
- A senha não é mais enviada ao SQL nem armazenada em texto puro: o sistema calcula o hash com `hashlib.scrypt` usando um `salt` único por usuário e compara com `hmac.compare_digest` (evitando diferenças óbvias de tempo na comparação).

#### Evoluções recomendadas caso vire aplicação real
1. **Rate limiting / bloqueio progressivo** para dificultar tentativas repetidas de adivinhação de senha.
2. **Logs de auditoria** (falhas e sucessos de login) sem jamais registrar senhas ou hashes.
3. **Banco e sessão seguros:** se migrar para web, usar HTTPS obrigatório, cookies `HttpOnly` + `Secure` + `SameSite` e menor privilégio na conta do banco.

#### Prevenção no fluxo (DevSecOps)
- Manter um teste unitário simples que valide que caracteres especiais no campo de usuário não concedem acesso nem quebram a consulta.
- Garantir revisão obrigatória (code review) e regra SAST contra montagem dinâmica de SQL.

#### Pergunta de fixação
> Com as suas próprias palavras: por que trocar a f-string pelo placeholder `?` elimina o SQL Injection mesmo quando a pessoa digita aspas ou palavras-chave de SQL no campo de usuário?
