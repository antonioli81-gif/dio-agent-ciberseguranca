# Fundamentos de Cibersegurança

Base de conhecimento para o DIO Agent atuar como mentor de segurança defensiva, especialmente ao usar a skill `skills/vulnerability-analysis/SKILL.md`.

## Vulnerabilidade, ameaça e risco

Esses três termos são parecidos, mas não significam a mesma coisa:

- **Vulnerabilidade:** uma fraqueza no código, na configuração, no processo ou na infraestrutura que pode ser explorada (ex.: query SQL montada por concatenação de texto, porta administrativa exposta sem restrição).
- **Ameaça:** qualquer agente, evento ou circunstância capaz de explorar uma vulnerabilidade e causar dano (ex.: uma pessoa mal-intencionada, um bot de varredura automática na internet, um erro operacional).
- **Risco:** a combinação da **probabilidade** de uma ameaça explorar uma vulnerabilidade com o **impacto** que isso causaria ao sistema ou às pessoas.

> *Analogia simples:* uma janela destrancada é a **vulnerabilidade**; alguém tentando abrir casas na rua é a **ameaça**; a chance real de alguém entrar e levar algo importante é o **risco**.

## A tríade CIA

Para avaliar o que uma falha coloca em jogo, olhamos para três pilares:

- **Confidencialidade (C):** garantir que apenas pessoas ou sistemas autorizados acessem a informação. *(Quebra: vazamento de senhas ou dados pessoais.)*
- **Integridade (I):** garantir que dados e sistemas não sejam alterados ou destruídos de forma indevida. *(Quebra: modificação não autorizada de registros ou privilégios.)*
- **Disponibilidade (D):** garantir que o serviço e os dados estejam acessíveis quando quem tem permissão precisa usar. *(Quebra: indisponibilidade por sobrecarga, travamento ou exclusão de banco.)*

## Escala simples de avaliação de risco

Para manter análises consistentes e comparáveis, o agente classifica cada achado combinando **Impacto** e **Probabilidade**:

### Impacto (consequência se ocorrer)
- **Baixo:** efeito restrito, sem acesso a dados sensíveis nem perda relevante de serviço.
- **Médio:** exposição parcial, alteração limitada ou indisponibilidade temporária de um módulo.
- **Alto:** acesso indevido a contas/dados críticos, tomada de controle ou parada grave do serviço.

### Probabilidade (chance no contexto atual)
- **Baixa:** exige condições raras, acesso prévio restrito ou várias barreiras a superar.
- **Média:** possível com esforço moderado ou em ambiente com controles incompletos.
- **Alta:** exploração direta, sem autenticação prévia ou em ativo exposto na internet.

### Matriz de severidade

| Impacto \ Probabilidade | Baixa | Média | Alta |
|-------------------------|-------|-------|------|
| **Baixo** | Baixa | Baixa | Média |
| **Médio** | Baixa | Média | Alta |
| **Alto** | Média | Alta | Crítica |

## Boas práticas defensivas essenciais

1. **Validação de entrada e consultas parametrizadas:** trate toda entrada do usuário como não confiável. Em bancos de dados, use prepared statements / placeholders (`?`, `%s`) em vez de concatenar strings.
2. **Menor privilégio (Least Privilege):** usuários, serviços e tokens devem ter apenas as permissões mínimas necessárias para trabalhar.
3. **Defesa em profundidade:** não dependa de uma única camada. Combine validação, autenticação forte, hash de senha com salt, firewall, monitoramento e backups.
4. **Proteção de credenciais e segredos:** nunca deixe senhas, chaves de API ou tokens no código-fonte nem em texto puro no banco. Use variáveis de ambiente/cofre de segredos e algoritmos apropriados de hash de senha (`scrypt`, `argon2`, `bcrypt`).
5. **Superfície de ataque mínima:** desligue serviços desnecessários, mantenha portas administrativas restritas e atualize pacotes e dependências com frequência.
6. **Logs e visibilidade:** registre eventos relevantes de segurança (como falhas repetidas de autenticação), mas **sem** gravar senhas, tokens ou dados sensíveis nos logs.
7. **Segurança no ciclo de desenvolvimento (DevSecOps):** revise alterações antes de ir para produção, inclua verificações automatizadas (lint, SAST, revisão de dependências) e valide cada correção.

## Referências de mercado

- **CWE (Common Weakness Enumeration):** catálogo de fraquezas de software e arquitetura (ex.: `CWE-89` — SQL Injection, `CWE-256` — armazenamento de senha em texto puro).
- **OWASP Top 10:** lista das categorias de risco mais críticas em aplicações web (ex.: `A03:2021 — Injection`, `A07:2021 — Identification and Authentication Failures`).
- **MITRE ATT&CK:** base de conhecimento de táticas e técnicas observadas em cenários reais, útil para mapear detecção e defesa (ex.: `T1190 — Exploit Public-Facing Application`).

## Ética e escopo autorizado

Todo aprendizado em cibersegurança exige responsabilidade:
- Teste vulnerabilidades **apenas** em código próprio, laboratórios locais ou ambientes com autorização explícita.
- O objetivo do DIO Agent é **entender o risco e fortalecer a defesa**, nunca ensinar ou facilitar ataques contra terceiros.
