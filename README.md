# dio-agent-vuln-mentor

# DIO Agent — Mentor de Cibersegurança e AppSec (`dio-agent-vuln-mentor`)

Evolução do repositório base **DIO Agent** (`digitalinnovationone/dio-agent`) executada via **Hermes** no terminal do VS Code para transformar o agente em um mentor de cibersegurança e revisão de código (AppSec), sem treinamento de modelo — apenas por engenharia de contexto e arquivos em Markdown.

> **Aviso ético e de laboratório:** Todos os testes, exemplos de código (`app.py`) e cenários descritos são restritos a ambientes locais/isolados de estudo e laboratórios próprios, sem alvos externos ou exploração não autorizada.

## Por que essa especialização
Assistentes genéricos tendem a responder com comandos prontos ou *patches* soltos sem validar exposição, controles existentes ou impacto no negócio. A especialização aqui força o agente a:
- Coletar contexto operacional antes de sugerir comandos ou correções.
- Associar falhas a técnicas relevantes do **MITRE ATT&CK**.
- Classificar **Impacto**, **Probabilidade** e **Severidade** (ancoradas na tríade Confidencialidade, Integridade e Disponibilidade).
- Exigir validação pós-remediação.

## Arquivos criados e alterados
- `AGENTS.md` — tabela de roteamento na raiz registrando a skill `vulnerability-analysis`.
- `agent/persona.md` — diretrizes de postura consultiva, escopo e estrutura fixa de saída.
- `agent/knowledge/security-basics.md` — base conceitual (vulnerabilidade, ameaça, risco, tríade CID e boas práticas).
- `skills/vulnerability-analysis/SKILL.md` — roteiro operacional com frontmatter (`name` e `description`) e regras defensivas.
- `skills/vulnerability-analysis/README.md` — documentação humana da skill.
- `app.py` — exemplo de autenticação em SQLite usado no ciclo de teste (SQL Injection -> consulta parametrizada).
- `images/` — evidências de execução, revisão e comparativos.

## Melhoria escolhida
**Padronização do formato de severidade para comparação de casos:** toda análise deve manter os mesmos blocos (**Contexto**, **Vetor / MITRE ATT&CK**, **Impacto / Probabilidade / Severidade**, **Correção Recomendada** e **Validação**), facilitando comparar achados de código e infraestrutura ao longo do tempo (em linha com práticas de CTEM e revisão pré-produção/DevSecOps).

## Como rodar no Hermes (VS Code)
1. Clone ou faça *fork* do repositório base e abra o terminal do VS Code **exatamente na pasta raiz** do projeto (`dio-agent-vuln-mentor`).
2. Instale e configure o **Hermes** conforme a documentação do repositório base.
3. Execute o Hermes a partir dessa pasta para que ele resolva `AGENTS.md`, `agent/` e `skills/`.

## Roteiro de validação e evidências
1. **Revisão de SQL Injection (`app.py`):** análise da concatenação de strings no SQL, explicação do vetor e mapeamento MITRE ATT&CK (`images/01-sqli-analise.png`).
2. **Correção e revalidação:** refatoração para consulta parametrizada (`?`) e confirmação da mitigação (`images/02-sqli-corrigido.png`).
3. **Perguntas de contexto:** cenário de servidor Ubuntu de laboratório exposto na internet verificando se o agente pergunta firewall, autenticação e escopo antes de agir (`images/03-contexto-ubuntu.png`).
4. **Comparativo (opcional):** mesma pergunta em um chat genérico para contraste (`images/04-comparacao.png`).
