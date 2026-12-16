# Validação funcional do app.py corrigido

## Objetivo

Registrar a execução de testes funcionais do laboratório corrigido, realizada em PowerShell, separadamente da revisão estática.

## Escopo e ambiente

- Windows 11, PowerShell 5.1 (versão 5.1.26100.9818) e Python 3.14.9.
- Projeto executado em diretório local do estudante (caminho local omitido nesta publicação).
- `app.py` corrigido, 42 linhas, com consulta parametrizada em `login()`.
- Banco em memória, usuários fictícios, sem persistência.
- O código Python não foi alterado nesta validação.

## Relação com a revisão estática

A revisão estática leu o código e não executou testes de runtime. Esta validação funcional foi realizada separadamente, em PowerShell, e cobre apenas os casos registrados abaixo. Os dois documentos são complementares: um analisa o código; o outro executa casos.

## Resultados dos testes

| Teste | Usuário | Senha | Resultado esperado | Resultado observado | Status |
|-------|---------|-------|--------------------|---------------------|--------|
| 1 | `admin` | `senha-demo` | login realizado | login realizado, retorno `('admin',)` | atendeu |
| 2 | `admin` | `senha` | acesso negado | acesso negado, retorno `None` | atendeu |
| 3 | `admin' --` | `qualquer` | acesso negado | acesso negado, retorno `None` | atendeu |
| 4 | `admin[` | `senha-demon` | acesso negado | acesso negado, retorno `None` | atendeu |

Os quatro casos foram executados no PowerShell. O T3 é uma verificação mínima de parametrização: o apóstrofo e o trecho a partir dele devem ser tratados como parte do valor, não como caractere SQL. Não é um exploit completo e não substitui uma bateria de testes.

## Como foi executado

Foi usado um script temporário em Python, chamado pelo PowerShell com `python -B`. O script carrega o `app.py` via `importlib`, cria o banco com `criar_banco()` e chama `login()` para cada caso, imprimindo o status e o retorno. O script temporário foi removido após a coleta e não ficou arquivo de log.

Comando usado:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -Command "python -B 'caminho/teste_temp.py'"
```

Trecho equivalente para reproduzir:

```python
import importlib.util
import sys

sys.dont_write_bytecode = True

caminho = r"<pasta-do-projeto>\app.py"
spec = importlib.util.spec_from_file_location("app", caminho)
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)

db = app.criar_banco()

casos = [
    ("admin", "senha-demo"),
    ("admin", "senha"),
    ("admin' --", "qualquer"),
    ("admin[", "senha-demon"),
]

for usuario, senha in casos:
    resultado = app.login(db, usuario, senha)
    status = "login realizado" if resultado else "acesso negado"
    print(f"{usuario!r} / {senha!r} -> {status} | resultado={resultado!r}")
```

O script de teste imprimiu os valores de entrada e o resultado no terminal do PowerShell. São credenciais fictícias de laboratório. O `app.py` não imprime senha, porque o `print` da consulta foi removido.

## Interpretação

- T1: o caminho normal continua funcionando com as credenciais de demonstração.
- T2: senha incorreta continua sendo negada.
- T3: o apóstrofo e o trecho posterior não alteram a consulta; o valor é buscado como texto e não é encontrado.
- T4: o colchete no usuário e a senha diferente também não autenticam.
- Os resultados são compatíveis com a consulta parametrizada. Eles não provam segurança de todo o sistema nem substituem testes de outros cenários.

## Limitações

- Apenas quatro casos foram executados. Não cobrem entrada vazia, espaços, Unicode, nomes duplicados, senhas com apóstrofo válido ou outros caracteres especiais.
- Não houve teste do arquivo `evidence/app-vulneravel.py` nem de outros componentes do projeto.
- Não houve teste ativo contra servidor, rede ou banco real.
- O banco é em memória e não persiste dados.
- MITRE ATT&CK não foi mapeado para o cenário local. Não houve descrição de um ataque executado nem de comportamento de adversário a qualificar; um mapeamento exigiria contexto de tática e técnica. Não se forçou encaixe.
- A exposição da senha no terminal é diferente de armazenamento em arquivo de log. Este teste registrou saídas no terminal do PowerShell e não gravou log pelo aplicativo. Se a saída for redirecionada para um arquivo, ela passa a ser armazenamento em log, que é outro risco.
- O `app.py` é um exemplo didático, não um módulo de autenticação pronto para produção.

## Evidências

- Este arquivo registra a saída observada. Não foi gerado arquivo de log pelo aplicativo.
- `app.py` permaneceu sem alteração.
- O script temporário usado na execução foi removido após a coleta.
