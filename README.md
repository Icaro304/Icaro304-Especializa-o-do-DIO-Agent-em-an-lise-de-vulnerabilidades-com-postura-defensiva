# DIO Agent – Especialização em Análise de Vulnerabilidades

## 🎯 Especialização dada ao agente
Transformei o DIO Agent em um **mentor de cibersegurança** focado em **análise de vulnerabilidades com postura defensiva**. O agente agora:
- Entende o contexto antes de sugerir qualquer comando.
- Avalia impacto, probabilidade e severidade.
- Cita a técnica do MITRE ATT&CK.
- Orienta a correção segura e valida a mitigação.

**Por quê?** Porque um profissional de segurança não sai disparando comandos: primeiro entende o ambiente, depois mede o risco e só então propõe a correção. A skill força esse comportamento.

## 📁 Arquivos criados ou alterados

| Arquivo | Tipo | Descrição |
|---|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Criado | Roteiro da skill (name + description + regras defensivas) |
| `skills/vulnerability-analysis/README.md` | Criado | Explicação da skill para pessoas |
| `agent/knowledge/security-basics.md` | Criado | Vulnerabilidade, ameaça, risco, tríade CIA e boas práticas |
| `agent/persona.md` | Alterado | Trecho de especialização em segurança defensiva |
| `AGENTS.md` | Alterado | Linha da skill na tabela de skills |
| `app.py` | Criado | Código vulnerável de teste (SQL Injection) |
| `README.md` | Alterado | Esta documentação |

## 🚀 Como rodar o agente no harness (Hermes)

1. Instale o Hermes conforme a documentação indicada no README do repositório base.
2. Clone o repositório base ou baixe o ZIP:
   ```bash
   git clone https://github.com/digitalinnovationone/dio-agent
   cd dio-agent
   ```
3. Abra o terminal **dentro da pasta do projeto** (importante: o Hermes precisa estar na pasta correta para encontrar os arquivos).
4. Rode o Hermes:
   ```bash
   hermes
   ```
5. Peça a análise:
   > "Como especialista em AppSec, analise o arquivo app.py e encontre a falha de segurança. Explique a exploração, cite a técnica do MITRE ATT&CK e reescreva o código corrigido."

## 🧪 Testes realizados

### 1. Análise do `app.py` vulnerável
O agente identificou a **SQL Injection** por concatenação direta da entrada do usuário, citou **MITRE ATT&CK T1190 (Exploit Public-Facing Application)**, classificou o impacto como **Alto**, a probabilidade como **Alta** e a severidade como **Crítica**, e propôs a correção com **consulta parametrizada**.

### 2. Correção e validação
Após substituir pela consulta parametrizada, o agente foi acionado novamente e confirmou que a SQL Injection foi mitigada.

### 3. Perguntas de contexto
Ao descrever um cenário (servidor Ubuntu de laboratório exposto na internet), o agente perguntou antes de sugerir comandos: qual a versão do Ubuntu, quais serviços estão expostos, se há dados sensíveis e qual o objetivo do teste.

## 🔄 Melhoria escolhida
**Formato padronizado de saída** (Contexto → Vulnerabilidade → MITRE ATT&CK → Impacto → Probabilidade → Severidade → Correção → Validação), permitindo comparar casos e integrar a revisão ao fluxo de desenvolvimento (DevSecOps).

## 📌 Checklist de entrega
- [x] Skill nova com `SKILL.md` contendo `name` e `description`
- [x] Skill listada na tabela do `AGENTS.md`
- [x] Testes usam apenas código e servidores próprios de laboratório
- [x] Todos os arquivos e pastas citados existem e têm conteúdo
- [x] Link do repositório (não de arquivo interno)
- [x] Repositório público na conta `Icaro304`
- [x] Nome do repositório legível, em minúsculas e sem acento

## 📚 Referências
- Repositório base: https://github.com/digitalinnovationone/dio-agent
- MITRE ATT&CK T1190: https://attack.mitre.org/techniques/T1190/
- OWASP Top 10: https://owasp.org/www-project-top-ten/
