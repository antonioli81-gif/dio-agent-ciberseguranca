# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me) — **evoluído com especialização em Cibersegurança Defensiva**.

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Neste repositório, o agente também foi **especializado como mentor de cibersegurança** apenas com arquivos Markdown (sem treinar nenhum modelo): antes de responder direto ou sugerir comandos, ele entende o contexto, avalia **impacto, probabilidade e severidade** e orienta correções defensivas.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🛡️ Especialização em Cibersegurança (Desafio DIO)

### Por que especializar o agente?

Um assistente genérico costuma responder rápido demais — despejando comandos de servidor ou correções soltas sem perguntar o ambiente, o risco ou o objetivo. A especialização transforma o DIO Agent em um **mentor de cibersegurança defensiva** que:

- **Pergunta o contexto antes de agir** (especialmente em cenários de servidor/infraestrutura).
- **Respeita escopo autorizado e ética** (sem exploits ofensivos prontos; foco total em defesa e estudo).
- **Avalia risco com critério consistente** usando tríade CIA, impacto, probabilidade e severidade.
- **Revalida a correção** depois que o estudante ajusta o código ou a configuração.

### O que foi criado ou alterado

| Ação | Arquivo / Pasta | Papel |
|------|-----------------|-------|
| Criado | [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Roteiro passo a passo de análise defensiva com regras, formato padronizado e revisão DevSecOps |
| Criado | [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Explicação da skill para pessoas, com prompts de teste |
| Criado | [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Base de conhecimento: vulnerabilidade, ameaça, risco, tríade CIA, matriz de severidade e boas práticas |
| Alterado | [`agent/persona.md`](agent/persona.md) | Adicionada a seção de mentalidade de cibersegurança defensiva |
| Alterado | [`AGENTS.md`](AGENTS.md) | Registrados `security-basics.md`, a skill `vulnerability-analysis` e a regra de escopo autorizado |
| Criado | [`examples/sql-injection-lab/`](examples/sql-injection-lab/) | Laboratório local antes/depois: `app_vulnerable.py`, `app_secure.py` e `README.md` |
| Criado | [`docs/evidencias/`](docs/evidencias/) | Análises padronizadas (SQLi antes/depois, cenário Ubuntu, comparativo e cenário extra de configuração) |
| Alterado | [`README.md`](README.md) | Documentação da especialização, melhoria escolhida, uso no harness e tabela de skills |

### Melhoria escolhida

Além do roteiro base de análise de vulnerabilidades, este projeto aplica **duas evoluções integradas**:

1. **Formato padronizado de relatório:** toda análise concluída segue exatamente os mesmos campos (Cenário, Causa raiz, Tríade CIA, Referências CWE/OWASP/MITRE ATT&CK, Impacto, Probabilidade, Severidade e Status), permitindo comparar casos diferentes lado a lado — como mostrado na tabela de [`docs/evidencias/05-cenario-extra-configuracao-insegura.md`](docs/evidencias/05-cenario-extra-configuracao-insegura.md).
2. **Prevenção no fluxo DevSecOps:** cada relatório inclui recomendações práticas do que verificar em code review, testes e CI/CD antes de levar uma alteração para produção.

### Como rodar no harness (ex.: Hermes no VS Code)

1. Instale um harness compatível com `AGENTS.md` (por exemplo, o **Hermes**, pela documentação oficial: https://hermes-agent.nousresearch.com/docs).
2. Clone este repositório (ou baixe o ZIP) e **abra a pasta do projeto** (a que contém `AGENTS.md`).
3. **Cuidado importante:** abra o terminal **dentro da pasta do projeto** (`dio-agent`) e rode `hermes`. Se o terminal estiver em outro diretório, o harness não encontra o `AGENTS.md`, as skills nem a base de conhecimento.
4. Converse normalmente usando os prompts de [`examples/sql-injection-lab/README.md`](examples/sql-injection-lab/README.md) ou [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md).

> 💡 **Sobre as imagens em [`docs/evidencias/`](docs/evidencias/README.md):** foram adicionados 4 **resumos visuais ilustrativos** em PNG (análise de `app_vulnerable.py`, revalidação de `app_secure.py`, cenário servidor Ubuntu e comparativo com chat genérico). Eles **não** são capturas reais do terminal do Hermes — se você rodar os prompts localmente no Hermes/VS Code, vale substituí-los pelos seus próprios prints.

### Galeria de resumos visuais (ilustrativos)

| Análise (`app_vulnerable.py`) | Revalidação (`app_secure.py`) |
|-------------------------------|-------------------------------|
| ![Análise app_vulnerable.py](docs/evidencias/01-analise-app-vulnerable.png) | ![Revalidação app_secure.py](docs/evidencias/02-validacao-app-secure.png) |

| Servidor Ubuntu (contexto primeiro) | Chat genérico vs DIO Agent |
|-------------------------------------|----------------------------|
| ![Cenário servidor Ubuntu](docs/evidencias/03-cenario-servidor-ubuntu.png) | ![Comparativo chat vs agente](docs/evidencias/04-comparativo-chat-vs-agente.png) |

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa falhas de forma defensiva com impacto, probabilidade, severidade e revisão DevSecOps | "Analise este app.py de laboratório e avalie o risco." |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

**🛡️ Análise de vulnerabilidades**

```
Quero fazer uma análise de segurança defensiva em um código ou cenário de laboratório.
- Ambiente / ativo: [ex: examples/sql-injection-lab/app_vulnerable.py ou servidor Ubuntu de lab]
- Exposição: [ex: local/isolado ou exposto na internet]
- Meu objetivo: [ex: encontrar falhas, avaliar severidade, revisar antes de produção ou validar correção]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente (+ mentalidade defensiva)
│   └── knowledge/           Base de conhecimento (DIO + fundamentos de cibersegurança)
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
│   └── vulnerability-analysis/  Skill de análise defensiva (SKILL.md + README.md)
├── examples/
│   └── sql-injection-lab/   Laboratório local de SQL Injection (antes e depois)
└── docs/
    ├── glossary.md          Glossário de termos
    ├── youcom-mcp.md        Como conectar a busca do You.com
    └── evidencias/          Relatórios padronizados e comparativos de teste
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
