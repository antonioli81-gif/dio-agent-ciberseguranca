# Evidência 04 — Comparativo: Chat Genérico vs DIO Agent Especializado

Comparação ilustrativa usando o mesmo cenário: *"Subi um servidor Ubuntu de laboratório exposto na internet e acho que ele não está seguro. O que eu faço?"*

| Critério | Chat genérico (sem skill/persona) | DIO Agent (com `vulnerability-analysis`) |
|----------|-----------------------------------|------------------------------------------|
| **Primeira reação** | Entrega uma lista longa de comandos (`apt`, `ufw`, `fail2ban`, `sshd_config`) logo na primeira mensagem. | Confirma escopo autorizado e pergunta o contexto (serviços expostos, forma de acesso SSH, objetivo do lab) **antes** de sugerir comandos. |
| **Risco operacional** | Pode fazer o iniciante alterar regras de firewall/SSH sem entender e perder acesso ao servidor. | Reduz risco ao validar acesso e ambiente antes de qualquer mudança. |
| **Avaliação de risco** | Lista dicas soltas, sem diferenciar o que é crítico do que é opcional. | Classifica **Tríade CIA**, **Impacto**, **Probabilidade** e **Severidade** usando a mesma matriz em todos os casos. |
| **Referências e mercado** | Raramente conecta o achado a frameworks ou ciclo de desenvolvimento. | Relaciona com **CWE**, **OWASP** e **MITRE ATT&CK** (quando confirmados) e inclui prevenção **DevSecOps**. |
| **Aprendizado do estudante** | Foco em copiar e colar comandos. | Foco em autonomia: explica o *porquê*, valida a correção e faz pergunta de fixação. |

## Conclusão

Nenhum modelo foi treinado para essa mudança: todo o ganho de comportamento vem dos arquivos em Markdown que o harness lê automaticamente (`AGENTS.md`, `agent/persona.md`, `agent/knowledge/security-basics.md` e `skills/vulnerability-analysis/SKILL.md`).
