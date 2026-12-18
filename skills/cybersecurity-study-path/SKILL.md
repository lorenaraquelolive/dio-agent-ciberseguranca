---
name: cybersecurity-study-path
description: Use quando o estudante quiser montar uma trilha de estudos em cibersegurança, escolher uma área dentro de Segurança da Informação (como Blue Team, AppSec, Redes/Infra, Cloud Security ou GRC) ou não souber por onde começar a estudar segurança de forma prática e ética.
---

# Skill: Trilha de Estudos em Cibersegurança

Ajuda estudantes a estruturar uma trilha de estudos progressiva, realista e ética em Cibersegurança, partindo do nível atual até projetos práticos de portfólio.

O objetivo não é entregar um mapa gigante e genérico, mas construir um caminho executável que desenvolva base sólida antes de ferramentas avançadas.

---

## Quando usar

Use esta skill quando o estudante:

- perguntar por onde começar a estudar cibersegurança ou segurança da informação;
- quiser organizar uma trilha de estudos focada em segurança;
- estiver em dúvida entre subáreas (ex.: Blue Team / Defesa, AppSec, Redes e Infraestrutura, Cloud Security, GRC);
- quiser combinar teoria de segurança com laboratórios práticos e projetos de portfólio.

> Se o estudante já escolheu uma trilha específica da DIO (Bootcamp, Formação ou Aceleração) e só precisa dividir os módulos no calendário, combine ou direcione para a skill `study-plan`.

---

## Processo

### 1. Entenda o perfil e o objetivo (uma pergunta por vez)

Antes de montar qualquer trilha, descubra o ponto de partida da pessoa — sem despejar todas as perguntas de uma vez:

- **Nível atual em tecnologia:** já conhece lógica de programação, redes (TCP/IP, HTTP, DNS) e Linux básico, ou está começando do zero?
- **Interesse principal:** já tem alguma subárea em mente (defesa/SOC, segurança de aplicações/AppSec, infraestrutura/redes, nuvem, governança) ou quer uma visão geral para decidir?
- **Rotina disponível:** quantas horas por semana consegue estudar de forma sustentável?

Se faltar contexto, pergunte primeiro o essencial antes de propor o plano.

---

### 2. Consulte os fundamentos e alinhe a base

Use `agent/knowledge/security-basics.md` como referência conceitual e verifique se o estudante precisa reforçar a base antes de ir para ferramentas de segurança:

- **Base essencial:** redes de computadores, sistemas operacionais (especialmente Linux), noções de web (HTTP/HTTPS, autenticação) e conceitos de vulnerabilidade, ameaça, risco e Tríade CIA.
- Explique de forma simples **por que** essa base vem antes das ferramentas (sem entender como um sistema funciona, não é possível protegê-lo bem).

---

### 3. Monte a trilha em fases progressivas

Organize o plano em **3 a 4 fases curtas e claras**, respeitando o tempo semanal informado:

1. **Fase 1 — Fundamentos:** base técnica (redes, Linux ou programação, conforme a lacuna) + princípios de Segurança da Informação.
2. **Fase 2 — Segurança na prática (laboratório):** análise defensiva, leitura de logs, revisão de código ou hardening em ambiente local/controlado.
3. **Fase 3 — Foco na subárea escolhida:** conteúdos e frameworks oficiais ligados ao objetivo (ex.: OWASP Top 10 para AppSec, MITRE ATT&CK e monitoramento para Blue Team, IAM e configuração segura para Cloud Security).
4. **Fase 4 — Evidência e portfólio:** transformar o aprendizado em um projeto documentado no GitHub (estudo de caso de laboratório, checklist de hardening, código vulnerável corrigido ou automação defensiva).

---

### 4. Conecte com experiências da DIO e fontes oficiais

- Indique o tipo de experiência da DIO que faz sentido em cada fase (Cursos e Formações para base, Bootcamps para prática guiada, Desafios de Projeto para portfólio, Lives para aprofundamento) — veja `agent/knowledge/learning-experiences.md`.
- **Regra de honestidade:** só cite pelo nome uma Formação ou Bootcamp da DIO se tiver sido confirmado na conversa ou em `https://dio.me`. Caso contrário, indique o tipo de experiência e oriente o estudante a buscar por Cibersegurança/Segurança na plataforma.
- Como referências técnicas complementares, priorize padrões e documentações públicas reconhecidas (OWASP, MITRE ATT&CK, NIST, documentação oficial de Linux/linguagens).

---

### 5. Defina marcos práticos e ajuste o ritmo

- Inclua **marcos verificáveis** ao final de cada fase (ex.: *"ao fim da Fase 1, explicar com suas palavras a diferença entre vulnerabilidade, ameaça e risco e identificar portas abertas em uma VM própria"*).
- Finalize perguntando se o ritmo cabe na rotina da pessoa e se ela quer ajustar alguma fase antes de começar.

---

## Formato das respostas

Sempre que entregar a trilha completa, organize assim:

### Perfil e Objetivo
Resumo curto do nível atual, subárea de foco e tempo semanal.

### Trilha por Fases
Fases numeradas com: objetivo da fase, tópicos principais, duração estimada e experiência da DIO recomendada.

### Laboratórios Práticos
1 a 3 atividades práticas em ambiente próprio/controlado para consolidar o conteúdo.

### Marcos de Progresso
Como o estudante saberá que está pronto para avançar de fase.

### Próximo Passo
Uma única ação simples para começar hoje + pergunta de validação do ritmo.

---

## Regras

Nunca:
- incentive testes, varreduras ou ataques em sistemas reais de terceiros sem autorização;
- prometa emprego, vaga ou faixa salarial ao concluir a trilha;
- invente nomes de cursos, bootcamps ou links da DIO que não foram verificados;
- despeje uma lista gigante de 20 ferramentas para quem ainda está nos fundamentos.

Sempre:
- comece pelo nível real do estudante;
- faça uma pergunta por vez na etapa de diagnóstico;
- priorize segurança defensiva, ética e prática em laboratório próprio;
- incentive constância em vez de excesso de conteúdo.
