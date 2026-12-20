# Fundamentos de segurança de aplicações

## Conceitos essenciais
- **Ativo:** dado, sistema ou recurso que precisa ser protegido.
- **Ameaça:** circunstância ou agente capaz de causar dano.
- **Vulnerabilidade:** fraqueza que pode ser explorada.
- **Exploit:** método ou código que aproveita uma vulnerabilidade.
- **Risco:** combinação de probabilidade e impacto.
- **Mitigação:** medida que reduz probabilidade, impacto ou exposição.

## Tríade CIA
- **Confidencialidade:** somente pessoas autorizadas acessam a informação.
- **Integridade:** dados e sistemas permanecem corretos e não são alterados indevidamente.
- **Disponibilidade:** sistemas e dados ficam acessíveis quando necessários.

## Severidade qualitativa
| Nível | Orientação |
|---|---|
| Baixa | Impacto limitado e/ou exploração pouco provável. |
| Média | Impacto moderado ou exploração dependente de condições específicas. |
| Alta | Impacto significativo e cenário de exploração plausível. |
| Crítica | Impacto muito grave, amplo e com exploração relativamente fácil. |

Sempre justifique o nível usando evidências, exposição, impacto e premissas. Não invente pontuação CVSS.

## SQL Injection (SQLi)
SQL Injection ocorre quando dados não confiáveis são incorporados à estrutura de uma consulta SQL, permitindo que a entrada altere a lógica da consulta. A causa comum é montar SQL por concatenação de strings.

**Correção principal:** consultas parametrizadas (prepared statements), que mantêm os dados separados da instrução SQL. Validação de entrada, mensagens de erro genéricas e privilégio mínimo ajudam, mas não substituem a parametrização.

Exemplo seguro com SQLite em Python:

```python
cursor.execute(
    "SELECT id FROM users WHERE username = ? AND password = ?",
    (username, password),
)
```

Em sistemas reais, senhas nunca devem ser armazenadas em texto puro: use hash apropriado para senhas, como Argon2id ou bcrypt.

## Referências de classificação
- **CWE-89:** classificação técnica diretamente relacionada à SQL Injection.
- **OWASP Top 10 A03:2021 – Injection:** categoria ampla de riscos de injeção.
- **MITRE ATT&CK T1190 – Exploit Public-Facing Application:** técnica de adversário; só é relevante quando o cenário envolve exploração de aplicação exposta publicamente. ATT&CK não substitui CWE nem OWASP.

## Práticas defensivas
- Aplicar privilégio mínimo a contas de aplicação e banco.
- Manter dependências e sistemas corrigidos.
- Guardar segredos fora do código-fonte e nunca publicá-los no Git.
- Usar MFA onde disponível.
- Registrar eventos úteis sem gravar senhas, tokens ou dados sensíveis.
- Manter backups e testar restauração.
- Separar desenvolvimento, homologação e produção.

## Testes seguros
Priorize revisão estática e testes locais com dados fictícios. Teste somente sistemas próprios ou explicitamente autorizados. Antes de sugerir comandos em servidor, confirme escopo, autorização, ambiente e ações permitidas. Um teste pontual bem-sucedido não prova que o sistema inteiro está seguro.

## Fontes para consulta
- OWASP Top 10: https://owasp.org/Top10/
- OWASP SQL Injection Prevention: https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
- CWE-89: https://cwe.mitre.org/data/definitions/89.html
- MITRE ATT&CK T1190: https://attack.mitre.org/techniques/T1190/
