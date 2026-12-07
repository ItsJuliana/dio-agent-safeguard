## Primeira consulta em insecureapp.py:

`Atue como um Especialista em AppSec. Leia o arquivo app.py nesta pasta. Identifique se existe alguma vulnerabilidade crítica, explique como um atacante poderia explorá-la, cite a técnica correspondente no MITRE ATT&CK e reescreva o código corrigindo a falha de uma forma segura.`

- Resposta do agente:
`Resultado da análise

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
https://attack.mitre.org/techniques/T1110/001/`

## Segunda consulta após ajustes no código:
`Atue como um Especialista em AppSec. Leia o arquivo app.py nesta pasta. Identifique se ainda existe alguma vulnerabilidade crítica.`

- Resposta do agente:
`Não encontrei vulnerabilidade crítica no `files/secureapp.py`. Ele usa consulta parametrizada e verifica hashes scrypt, então não há evidência de SQL Injection nem de comparação de senha em texto puro nessearquivo.`

## Terceira consulta após ajustes no agente e adição de uma nova skill:
`Quero analisar uma vulnerabilidade

Tenho um servidor Ubuntu exposto na internet.
Não sei por onde começar.`

- Resposta do agente:
`Vamos começar sem fazer varreduras nem testes que possam afetar o servidor. Não compartilhe o IP ou credenciais aqui.

Você administra esse servidor ou tem autorização explícita para avaliar a segurança dele?`