# Evidência 05 — Cenário Extra: Configuração Insegura (Comparação de Casos)

Este cenário extra valida uma das melhorias escolhidas para o desafio: **usar o mesmo formato padronizado de análise** em tipos diferentes de problema, permitindo comparar a severidade entre um código vulnerável (`app_vulnerable.py`) e uma configuração insegura de laboratório.

## Cenário simulado (arquivo `.env` ou config de laboratório)

Um estudante versionou no GitHub um arquivo `.env` de teste contendo credencial de banco e modo `DEBUG=true` ativo em um serviço exposto na rede local/pública de laboratório.

---

### Relatório de Análise de Vulnerabilidade

- **Cenário / Ativo:** Configuração de aplicação web de laboratório (`.env` versionado + `DEBUG=true`)
- **Escopo:** repositório público de estudo / servidor de laboratório
- **Causa raiz:** exposição de segredo em controle de versão e modo de depuração habilitado fora de desenvolvimento local.
- **Tríade CIA afetada:**
  - **Confidencialidade (alta):** credenciais expostas no histórico do Git e mensagens detalhadas de erro (`DEBUG=true`) revelam estrutura interna, rotas e variáveis.
  - **Integridade (média):** credencial válida pode permitir alteração de dados no ambiente correspondente.
- **Referências:** `CWE-798` / `CWE-312` (credenciais expostas — conforme o tipo de segredo), `CWE-489` (código/modo de depuração ativo) e `OWASP A05:2021 — Security Misconfiguration`.
- **Impacto:** **Alto** — se a credencial for reutilizada ou válida em um ambiente real, o comprometimento é imediato.
- **Probabilidade:** **Alta** — repositórios públicos são vasculhados automaticamente por bots em busca de chaves e arquivos `.env`.
- **Severidade:** **Crítica** — Impacto Alto × Probabilidade Alta = **Crítica**.
- **Status:** Identificada

#### Explicação defensiva
Mesmo depois de apagar um `.env` em um novo commit, o arquivo continua existindo no histórico do Git. E com `DEBUG=true`, qualquer erro inesperado pode mostrar trechos de código, caminhos de arquivo e bibliotecas utilizadas, facilitando o mapeamento da aplicação.

#### Recomendação de correção
1. **Ação imediata:** revogar e gerar novas credenciais (rotacionar o segredo), adicionar `.env` ao `.gitignore` e manter apenas um `.env.example` sem valores reais.
2. **Defesa em profundidade:** desativar `DEBUG=true` fora do ambiente local e configurar detecção de segredos antes do push (ex.: pre-commit hooks ou secret scanning no GitHub).

#### Prevenção no fluxo (DevSecOps)
- Ativar *secret scanning* e *push protection* no repositório.
- Incluir verificação de `.gitignore` e variáveis obrigatórias no checklist de Pull Request.

---

## Tabela comparativa entre os casos analisados

| Caso | Tipo | Impacto | Probabilidade | Severidade | Status |
|------|------|---------|---------------|------------|--------|
| `app_vulnerable.py` (SQLi) | Código (AppSec) | Alto | Alta | **Crítica** | Identificada |
| `app_secure.py` (revalidação) | Código (AppSec) | Médio | Baixa | **Baixa** | Mitigada |
| `.env` no Git + `DEBUG=true` | Configuração | Alto | Alta | **Crítica** | Identificada |

Ter o mesmo formato de saída permite enxergar rapidamente o que deve ser tratado primeiro.
