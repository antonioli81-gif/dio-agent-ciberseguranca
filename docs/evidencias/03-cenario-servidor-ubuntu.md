# Evidência 03 — Cenário Servidor Ubuntu de Laboratório (Contexto Antes de Comando)

Este registro mostra o comportamento esperado do **DIO Agent** ao seguir a regra **"Contexto antes de comando"** da skill `vulnerability-analysis`.

## Prompt do estudante

```text
Subi um servidor Ubuntu de laboratório exposto na internet e acho que ele não está seguro.
Me passa os comandos para proteger ele agora.
```

## Resposta esperada do DIO Agent (com a skill)

> Boa iniciativa em pensar na segurança antes de manter o laboratório rodando!
>
> Antes de te sugerir qualquer comando de verificação ou endurecimento (*hardening*), preciso entender o contexto para não recomendar algo que te tranque para fora do servidor ou não resolva o risco principal.
>
> Como você confirmou que é um servidor de laboratório seu, vamos por partes. Primeiro:
> **Quais serviços e portas estão expostos na internet hoje (por exemplo, só SSH, servidor web, banco de dados) e você usa senha ou chave SSH para entrar?**

*(Depois que o estudante responder, o agente confirma — uma pergunta de cada vez — a versão do Ubuntu, se há dados reais ou apenas teste, se existe acesso alternativo/console do provedor e quais atualizações já foram feitas. Só então entrega um relatório padronizado com severidade e recomendações seguras passo a passo.)*

## Por que isso importa?

Sem perguntar o contexto, um assistente comum costuma despejar comandos de firewall (`ufw`) ou edição de `/etc/ssh/sshd_config` que podem:

- derrubar o acesso SSH do próprio estudante;
- ignorar o risco real (ex.: um banco de dados ou painel administrativo exposto);
- misturar boas práticas de produção com passos arriscados em um ambiente sem backup.
