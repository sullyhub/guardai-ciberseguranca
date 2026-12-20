# Laboratório local: SQL Injection

Este laboratório didático contém dois exemplos independentes com SQLite em memória e dados fictícios:

- `vulnerable_app.py`: demonstra uma consulta montada por concatenação de strings (intencionalmente vulnerável).
- `app.py`: demonstra a correção com consulta parametrizada.

## Como executar
Requer Python 3. Abra um terminal nesta pasta e execute:

```bash
python vulnerable_app.py
python app.py
```

Execute um arquivo por vez. Ambos usam banco em memória, não abrem portas de rede e não acessam serviços externos. Use somente para aprendizado local.

## O que observar
Na versão vulnerável, a entrada do usuário é incorporada diretamente ao texto SQL. Na versão corrigida, os valores são enviados separadamente como parâmetros. Isso impede que os valores sejam interpretados como parte da estrutura da consulta.

A referência técnica é CWE-89 (SQL Injection). Em sistemas reais, também armazene senhas usando hash apropriado (por exemplo, Argon2id ou bcrypt); este laboratório usa credenciais fictícias em texto simples apenas para manter o exemplo pequeno.

Este exercício não é uma auditoria completa nem prova a segurança de uma aplicação real.
