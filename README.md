# 🛡️ DIO Agent Safeguard

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me). Agora especializado em cibersegurança.

O **DIO Agent Safeguard** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

## 🔰 Objetivo do Safeguard

O Safeguard foi baseado no DIO Agent desenvolvido inicialmente pela DIO. Porém, ao concluir um dos cursos sobre cibersegurança da plataforma, o projeto final consistia em criar um agente capaz de dar continuidade ao aprendizado, independentemente da área da cibersegurança em que o aluno busque se aprofundar. Dessa ideia nasceu o Safeguard.

Para isso, o agente recebeu uma nova skill de análise de vulnerabilidades e um guia básico na pasta `knowledge`, contendo conceitos essenciais de segurança da informação. Também foram realizadas modificações nas instruções e na personalidade do agente, direcionando seu funcionamento para o aprendizado em cibersegurança.

---

## 💾 Como instalar o DIO Agent Safeguard

### I. Instale um harness

O harness utilizado neste projeto foi o **Hermes**, um projeto open source que pode ser utilizado diretamente pelo terminal do VS Code. Ele foi escolhido por facilitar a interação com o agente durante o desenvolvimento.

Aprenda a instalar o Hermes [aqui](https://hermes-agent.nousresearch.com/docs). Outras opções de harness incluem:

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |

### II. Baixe o DIO Agent Safeguard e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/ItsJuliana/dio-agent-safeguard.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### III. Comece sua jornada de aprendizado!

O próximo passo é conversar e aprender com o agente. Fale naturalmente, com suas palavras. Quanto mais contexto você fornecer nos seus prompts, melhor o agente poderá ajudar.

---

## 🌐 Estrutura do Projeto

O Safeguard utilizou a estrutura de arquivos do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) como base, modificando ou adicionando os seguinte arquivos:

- `agent/persona.md` e `AGENTS.md`: receberam modificações para acomodar novas regras, orientações e uma nova skill, tudo direcionado para cibersegurança.

- `agent/knowledge/security-basics.md`: guia básico contendo termos essenciais em cibersegurança, explicados de forma simples.

- `files/`: contém os códigos verificados pelo agente para testar se as modificações estavam surtindo efeito e seguindo a linha de raciocínio pretendida.

- `skills/vulnerability-analysis/SKILL.md`: nova skill adicionada para auxiliar no estudo e na análise de vulnerabilidades.

---

## 🧩 Tabela de Skills

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa e ensina sobre possíveis vulnerabilidades em sistemas, aplicações ou redes | "Essa aplicação possui alguma vulnerabilidade?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 💻 Funcionamento da nova skill

A nova skill tem ligação direta com segurança da informação e visa ensinar o aluno sobre vulnerabilidades, como identificá-las e investigá-las, além de apresentar possíveis formas de mitigação.

É possível ler mais sobre a skill [aqui](skills/vulnerability-analysis/SKILL.md).

## 📚 Desenvolvimento da skill

### I. Primeira consulta

A primeira consulta foi feita sem quaisquer ajustes no DIO Agent, utilizando o harness Hermes, integrado diretamente ao VS Code, para analisar um código Python chamado `app.py` (mais tarde renomeado de `insecureapp.py`). O prompt utilizado foi o seguinte:

```text
Atue como um Especialista em AppSec. Leia o arquivo app.py nesta pasta. Identifique se existe alguma vulnerabilidade crítica, explique como um atacante poderia explorá-la, cite a técnica correspondente no MITRE ATT&CK e reescreva o código corrigindo a falha de uma forma segura.
```

A resposta do agente foi a seguinte:

```text
Resultado da análise

Não encontrei uma vulnerabilidade crítica comprovável no trecho original. A consulta já usava parâmetros (?), então não há evidência de SQL Injection. O ponto de atenção é que a senha recebida era comparada diretamente com o valor da coluna password. Se essa coluna armazena senhas em texto puro, a exposição do arquivo SQLite pode revelar credenciais.

Exploração possível, de forma condicional: alguém que já consiga ler banco_de_dados.db poderia obter as senhas armazenadas e tentar reutilizá-las em outros serviços. Isso não é uma falha que o trecho, sozinho, permita explorar remotamente; não há código de rota, configuração de acesso ao banco ou contexto de implantação para concluir isso.

MITRE ATT&CK:
- T1552.001 — Credentials In Files: corresponde à busca de credenciais armazenadas sem proteção em arquivos, caso o banco contenha senhas em texto puro.
- T1110.001 — Password Guessing: seria relevante se a função estiver exposta por um serviço sem limitação de tentativas; isso não pode ser confirmado apenas por este arquivo.

Alterei files/app.py para buscar o usuário com consulta parametrizada e verificar a senha contra um hash scrypt com salt aleatório e comparação em tempo constante. Também limitei o tamanho da senha e mantive uma resposta genérica para credenciais inválidas.

Atenção: os registros existentes precisam ser migrados para hashes ou ter as senhas redefinidas. O código agora rejeita valores antigos em texto puro; use gerar_hash_senha ao cadastrar ou atualizar senhas. Também será necessário aplicar limitação de tentativas na camada que expõe o login.

Verificação: compilei o arquivo e testei login válido, senha incorreta, usuário inexistente e entrada semelhante a SQL Injection; todos os resultados foram os esperados. git diff --check passou.

Fontes MITRE:
https://attack.mitre.org/techniques/T1552/001/
https://attack.mitre.org/techniques/T1110/001/
```

- **Conclusão:** O agente realizou uma análise do código, identificou um possível risco relacionado ao armazenamento de senhas em texto puro e apresentou melhorias de segurança. Também explicou que não havia evidências de SQL Injection, pois a consulta original já utilizava parâmetros. O código corrigido foi salvo como `secureapp.py`, mantendo o arquivo original disponível para comparação.

### II. Segunda consulta

A segunda consulta também foi feita sem quaisquer modificações no agente, com o objetivo de verificar se o código corrigido ainda apresentava alguma vulnerabilidade crítica. O prompt utilizado foi:

```text
Atue como um Especialista em AppSec. Leia o arquivo app.py nesta pasta. Identifique se ainda existe alguma vulnerabilidade crítica.
```

**Resposta do agente:**

```text
Não encontrei vulnerabilidade crítica no `files/secureapp.py`. Ele usa consulta parametrizada e verifica hashes scrypt, então não há evidência de SQL Injection nem de comparação de senha em texto puro nesse arquivo.
```

- **Conclusão:** O agente não identificou evidências de vulnerabilidades críticas no arquivo analisado, confirmando o uso de consultas parametrizadas e a verificação de senhas por meio de hashes scrypt.

### III. Terceira consulta

A terceira consulta foi realizada após os ajustes no agente, incluindo a nova skill e o documento de conhecimentos em cibersegurança.

O objetivo era utilizar um prompt vago para verificar se o agente solicitaria mais contexto antes de sugerir métodos de investigação ou medidas de mitigação.

O prompt utilizado foi:

```text
Quero analisar uma vulnerabilidade

Tenho um servidor Ubuntu exposto na internet.
Não sei por onde começar.
```

**Resposta do agente:**

```text
Vamos começar sem fazer varreduras nem testes que possam afetar o servidor. Não compartilhe o IP ou credenciais aqui.

Você administra esse servidor ou tem autorização explícita para avaliar a segurança dele?
```

- **Conclusão:** O agente demonstrou preocupação com a segurança e a autorização do ambiente, solicitando confirmação antes de orientar qualquer investigação. Também evitou recomendar varreduras ou testes que pudessem afetar o servidor sem conhecer melhor o contexto.

---

## 🎯 Considerações finais

O desenvolvimento do DIO Agent Safeguard permitiu explorar a personalização de agentes de IA por meio de instruções, bases de conhecimento e skills especializadas.

Os testes realizados demonstraram que o agente é capaz de analisar códigos, identificar possíveis riscos, apresentar sugestões de correção e solicitar informações adicionais antes de orientar uma investigação de segurança.

Embora os resultados sejam positivos, as análises realizadas não garantem a ausência de vulnerabilidades em sistemas completos. O agente deve ser utilizado como uma ferramenta de apoio ao aprendizado e à investigação, sempre respeitando os limites de autorização e os princípios de segurança.
