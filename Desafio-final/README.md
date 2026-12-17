# 🛡️ Desafio Final — DIO Agent (Especialização Purple Team)

Este repositório apresenta a evolução do projeto **DIO Agent** (`dio-agent/`) com uma nova especialização voltada à **Análise de Vulnerabilidades com visão Purple Team**, executada no harness **Hermes**.

---

## 1. A especialização dada ao agente e por quê

O agente foi especializado na skill **[`vulnerability-analysis`](dio-agent/skills/vulnerability-analysis/SKILL.md)**, que orienta o DIO Agent a atuar como um(a) mentor(a) de cibersegurança com foco em **Purple Team**.

**Por quê?**
No aprendizado de segurança da informação, é comum estudar ataque (**Red Team**) e defesa (**Blue Team**) de forma separada. Essa especialização une as duas perspectivas no mesmo fluxo de mentoria para que o estudante:

- **Compreenda o risco ofensivo (Red Team):** identifique a superfície de ataque, as pré-condições da falha e o impacto prático em confidencialidade, integridade e disponibilidade — sem receber exploits ou payloads prontos para atacar alvos reais;
- **Aplique a resposta defensiva (Blue Team):** entenda como corrigir a vulnerabilidade na raiz (*hardening*), o que registrar em logs/telemetria sem vazar dados sensíveis e como detectar tentativas de abuso;
- **Valide o ciclo completo (Purple Team):** confirme com as próprias palavras qual era a brecha, por que a correção bloqueia o abuso e como monitorar regressões.

---

## 2. Quais arquivos foram criados ou alterados

- **Skill (criados):**
  - [`dio-agent/skills/vulnerability-analysis/SKILL.md`](dio-agent/skills/vulnerability-analysis/SKILL.md) — guia passo a passo da skill (escopo, análise Red Team, resposta Blue Team, fechamento Purple Team e limites éticos).
  - [`dio-agent/skills/vulnerability-analysis/README.md`](dio-agent/skills/vulnerability-analysis/README.md) — visão geral da skill e do fluxo de uso.
- **AGENTS.md (alterado):**
  - [`dio-agent/AGENTS.md`](dio-agent/AGENTS.md) — registro da skill `Análise de vulnerabilidades` (`skills/vulnerability-analysis/SKILL.md`) na tabela oficial de **Skills**, permitindo que o harness e o agente identifiquem quando acioná-la.
- **Persona (`persona.md`) e Conhecimento (`knowledge/`):**
  - [`dio-agent/agent/persona.md`](dio-agent/agent/persona.md) e [`dio-agent/agent/knowledge/`](dio-agent/agent/knowledge/) foram preservados sem alterações estruturais para manter a identidade base do mentor da DIO. A postura técnica de especialista em Purple Team foi encapsulada na seção **Persona e postura** de `skills/vulnerability-analysis/SKILL.md`.
- **Documentação e artefatos de laboratório/teste (criados/alterados):**
  - [`README.md`](README.md) (raiz) — documentação da entrega do desafio final, preservando o [`dio-agent/README.md`](dio-agent/README.md) original.
  - [`dio-agent/agent/app.py`](dio-agent/agent/app.py), [`dio-agent/agent/schema.sql`](dio-agent/agent/schema.sql), [`dio-agent/requirements.txt`](dio-agent/requirements.txt) e [`dio-agent/tests/test_app.py`](dio-agent/tests/test_app.py) — laboratório prático de autenticação segura em Python/SQLite com *hashing* Argon2id, consultas SQL parametrizadas e testes unitários.
  - [`dio-agent/.gitignore`](dio-agent/.gitignore) — inclusão de regras para ignorar cache Python (`__pycache__/`, `*.py[cod]`).

---

## 3. Como rodar o agente no harness (Hermes) e a melhoria escolhida

### Como rodar no Hermes

1. Instale e configure o **Hermes** conforme a [documentação oficial](https://hermes-agent.nousresearch.com/docs).
2. No terminal, acesse a pasta onde está o `AGENTS.md` (`dio-agent/`) e inicie o Hermes:
   ```bash
   cd dio-agent
   hermes
   ```
3. O Hermes lê automaticamente o `AGENTS.md` e reconhece as skills em `skills/`. Para usar a especialização, envie uma dúvida de segurança ou um código para análise, por exemplo:
   ```text
   Quero analisar possíveis vulnerabilidades neste código/configuração com visão de Purple Team.
   - Artefato: [cole o código, Dockerfile, endpoint ou relatório de scanner]
   - Ambiente: [laboratório de estudo / desafio da DIO]
   - Minha dúvida ou suspeita: [ex: risco de SQL Injection, armazenamento de senha e monitoramento]
   ```

### Melhoria escolhida

Além da criação e integração da skill `vulnerability-analysis`, foi implementado um **laboratório prático de autenticação segura com testes automatizados** (`dio-agent/agent/app.py`, `dio-agent/agent/schema.sql` e `dio-agent/tests/test_app.py`), aplicando na prática os princípios defendidos pela skill:
- **Proteção contra SQL Injection:** uso de consultas parametrizadas no SQLite (`?`);
- **Armazenamento seguro de credenciais:** *hashing* de senhas com **Argon2id** (`argon2-cffi`);
- **Prevenção de regressão:** suíte de 5 testes unitários validando login, rejeição de hash inválido e resistência a entradas com aspas.

Para executar os testes localmente:
```bash
cd dio-agent
pip install -r requirements.txt
python -m unittest discover -s tests -v
```
