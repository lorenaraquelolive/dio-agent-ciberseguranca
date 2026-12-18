# DIO Agent: Especialização em Cibersegurança (AppSec & Análise de Vulnerabilidades)

Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) transformando-o em um **mentor defensivo de Cibersegurança**. Em vez de apenas apontar falhas ou entregar comandos prontos, o agente atua como um analista de segurança: investiga o contexto primeiro, explica os fundamentos teóricos, avalia o risco (**impacto, probabilidade e severidade**) e orienta a correção de forma didática.

---

## Por que esta especialização?

Quem está começando em tecnologia ou segurança da informação costuma receber respostas genéricas de chats comuns — muitas vezes comandos prontos sem contexto, sem avaliação de risco e sem explicar o *porquê* da falha.

Esta especialização foi criada para que o DIO Agent:
- **Pergunte o contexto antes de agir** (ambiente de estudo ou produção, tecnologia, ativos envolvidos);
- **Ensine segurança defensiva**, conectando falhas reais aos princípios de Confidencialidade, Integridade e Disponibilidade (Tríade CIA);
- **Desenvolva pensamento crítico**, guiando o estudante pelo mesmo raciocínio usado por profissionais de AppSec e Análise de Vulnerabilidades.

---

## Arquivos criados e alterados

| Arquivo | Tipo | O que foi feito |
|---------|------|-----------------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Criado | Roteiro completo da skill `vulnerability-analysis` (com `name` e `description`), definindo quando ativar, fluxo em 6 etapas, formato de resposta e regras defensivas. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Criado | Documentação para humanos explicando o objetivo e o fluxo da skill de análise de vulnerabilidades. |
| [`skills/cybersecurity-study-path/SKILL.md`](skills/cybersecurity-study-path/SKILL.md) | Criado | Nova skill para montar trilhas de estudos progressivas e éticas em cibersegurança, respeitando o nível, a subárea e o tempo do estudante. |
| [`skills/cybersecurity-study-path/README.md`](skills/cybersecurity-study-path/README.md) | Criado | Documentação explicando o objetivo e o fluxo da skill de trilha de estudos em cibersegurança. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Criado | Base de conhecimento com definições de vulnerabilidade, ameaça, risco, Tríade CIA (Confidencialidade, Integridade e Disponibilidade) e boas práticas defensivas. |
| [`agent/persona.md`](agent/persona.md) | Alterado | Adicionada a seção **Especialização em Segurança**, orientando a postura de mentor defensivo que faz perguntas antes de responder. |
| [`AGENTS.md`](AGENTS.md) | Alterado | Registrada a habilidade `vulnerability-analysis` para que o agente saiba quando acioná-la. |
| [`agent/app.py`](agent/app.py) | Criado | Código de laboratório usado para testar a detecção de SQL Injection e validar a versão corrigida com consulta parametrizada e hash seguro de senha. |

---

## Melhorias escolhidas

Além de reproduzir o fluxo base do desafio, foram aplicadas evoluções para deixar o agente mais completo:

1. **Nova skill — Trilha de Estudos em Cibersegurança (`skills/cybersecurity-study-path/`):** uma das evoluções sugeridas no desafio. Antes de recomendar conteúdos, o agente faz perguntas de diagnóstico (uma por vez) sobre nível atual, interesse (Blue Team, AppSec, Redes/Infra, Cloud Security ou GRC) e tempo semanal, e só então monta uma trilha por fases conectada a laboratórios éticos e experiências da DIO.
2. **Padronização do formato de análise e matriz de risco na skill `vulnerability-analysis`:** o arquivo `skills/vulnerability-analysis/SKILL.md` define um formato estruturado de saída (`Resumo`, `Conceito`, `Impacto`, `Investigação`, `Correção` e `Aprendizado`) combinado com classificação consistente de **Impacto, Probabilidade e Severidade** (`Baixa`, `Média`, `Alta` e `Crítica`), permitindo comparar diferentes cenários sob os mesmos critérios.
3. **Endurecimento completo do código de laboratório (`agent/app.py`):** além de mitigar o SQL Injection com consulta parametrizada (`?`), o código corrigido também elimina o armazenamento de senha em texto puro usando `hashlib.scrypt` com *salt*, comparação em tempo constante via `hmac.compare_digest` (mitigando *timing attacks*) e gerenciamento seguro de conexão com `with sqlite3.connect(...)`.

---

## Evidências dos testes (Laboratório)

Todos os testes foram realizados exclusivamente em código e ambiente locais de laboratório.

### 1. Análise AppSec do código vulnerável (`agent/app.py`)

O agente identifica a falha crítica de **SQL Injection (`CWE-89` / OWASP A03:2021)**, aponta falhas secundárias (como senha em texto puro `CWE-256`), explica o vetor de exploração, mapeia a técnica no **MITRE ATT&CK (`T1190 — Exploit Public-Facing Application`)** e propõe o código corrigido com explicação didática:

![Identificação de SQL Injection e falhas secundárias no app.py](images/analise_app.png)

![Explicação de como um atacante exploraria a falha e seus impactos](images/analise_app_2.png)

![Mapeamento no MITRE ATT&CK (T1190) e início do código corrigido](images/analise_app_3.png)

![Código corrigido com consulta parametrizada, scrypt e hmac.compare_digest](images/analise_app_4.png)

![Resumo didático do que mudou no código e por quê](images/analise_app_5.png)

---

### 2. Nova varredura e validação da correção (`agent/app.py`)

Após aplicar a correção no arquivo, uma nova varredura confirma que o SQL Injection (`CWE-89`), a senha em texto puro (`CWE-256`) e a exposição excessiva de dados foram mitigados — e o agente ainda sugere pontos opcionais de *hardening* (baixa severidade):

![Tabela de validação confirmando mitigação de SQL Injection e falhas secundárias](images/valida.png)

![Sugestões opcionais de hardening em baixa severidade após a correção](images/valida2.png)

---

### 3. Teste da skill `vulnerability-analysis` em cenário de servidor Ubuntu (laboratório)

Ao apresentar um servidor Ubuntu de laboratório exposto na internet, o agente segue a skill e a persona defensiva: **pergunta o contexto antes de sugerir qualquer comando** e organiza o levantamento inicial sem presumir falhas sem evidências:

![Agente pedindo contexto antes de sugerir comandos no cenário de servidor Ubuntu](images/ubuntu.png)

![Agente estruturando o levantamento defensivo inicial com base no contexto informado](images/ubuntu2.png)

---

### 4. Novo cenário na skill `vulnerability-analysis` (Configuração insegura em API)

Para validar a skill em outro contexto (configuração insegura de API com `Access-Control-Allow-Origin: *` e endpoint de usuários sem autenticação), o agente mantém o formato padronizado (**Resumo**, **Conceito** com `CWE-306`, `CWE-942` e Tríade CIA, **Correção** defensiva e **Aprendizado** com pergunta de checagem):

![Análise estruturada (Resumo e Conceito) de API com CORS permissivo e ausência de autenticação](images/novo_cenario.png)

![Recomendações defensivas (Correção) e síntese com verificação de entendimento (Aprendizado)](images/novo_cenario2.png)

---

### 5. Teste da nova skill `cybersecurity-study-path` (Trilha de Estudos)

Ao receber o pedido *"Quero começar a estudar cibersegurança, mas estou perdido"*, o agente aciona a skill `cybersecurity-study-path` e evita entregar um plano genérico: conduz o diagnóstico **uma pergunta por vez** (primeiro a base técnica, depois a subárea de interesse):

![Agente conduzindo diagnóstico por perfil, uma pergunta por vez, na skill cybersecurity-study-path](images/teste_nova_skill.png)

---

## Como rodar o agente

1. **Clone este repositório** e entre na pasta do projeto:

```bash
git clone <https://github.com/lorenaraquelolive/dio-agent-ciberseguranca.git>
cd <dio-agent-ciberseguranca>
```

2. **Abra o terminal na raiz da pasta do projeto** (passo essencial para que o harness encontre `AGENTS.md`, `agent/` e `skills/`).

3. **Inicie o harness** (por exemplo, o Hermes ou outro harness compatível com o padrão `AGENTS.md`):

```bash
hermes
```

4. **Teste a especialização** com cenários de laboratório, como:
   - *"Atue como especialista em AppSec e analise o arquivo `agent/app.py` em busca de vulnerabilidades."*
   - *"Tenho um servidor Ubuntu de laboratório exposto na internet e quero analisar se ele está seguro. Por onde começo?"*

---

## Estrutura do projeto

```text
.
├── AGENTS.md
├── CLAUDE.md
├── README.md
├── agent/
│   ├── app.py
│   ├── persona.md
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md
├── docs/
│   ├── glossary.md
│   └── youcom-mcp.md
├── images/
│   ├── analise_app.png
│   ├── analise_app_2.png
│   ├── analise_app_3.png
│   ├── analise_app_4.png
│   ├── analise_app_5.png
│   ├── novo_cenario.png
│   ├── novo_cenario2.png
│   ├── teste_nova_skill.png
│   ├── ubuntu.png
│   ├── ubuntu2.png
│   ├── valida.png
│   └── valida2.png
└── skills/
    ├── README.md
    ├── ai-builder-path/
    ├── cybersecurity-study-path/
    │   ├── README.md
    │   └── SKILL.md
    ├── explain-concept/
    ├── portfolio-review/
    ├── study-plan/
    ├── unblock-challenge/
    ├── vulnerability-analysis/
    │   ├── README.md
    │   └── SKILL.md
    └── web-search/
```
