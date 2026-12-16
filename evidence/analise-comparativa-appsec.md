# Análise comparativa: app.py vulnerável e app.py corrigido

**Escopo:** comparação entre `evidence/app-vulneravel.py` (versão vulnerável) e `app.py` (versão corrigida).
**Método:** análise estática, leitura dos dois arquivos e rastreamento do caminho dos dados até a execução da consulta.
**Observação importante:** esta análise é estática e não executou testes de runtime. A validação funcional foi realizada separadamente, em PowerShell, e está registrada em `evidence/validacao-funcional.md`.

## 1. Resumo

A função `login()` da versão vulnerável monta a consulta SQL com f-string, inserindo `usuario` e `senha` diretamente no texto da instrução, e a executa sem parâmetros. Isso permite que o valor digitado seja interpretado como parte da SQL, o que possibilita contornar a verificação de senha. A versão corrigida mantém a estrutura fixa com dois marcadores `?` e passa os valores como tupla no segundo argumento de `execute()`, além de ter removido o `print` que exibia a consulta e a senha. A injeção de SQL foi mitigada nesse ponto. Permanecem riscos secundários, principalmente o armazenamento de senha em texto puro e as credenciais fixas de demonstração, que não fazem parte da alteração solicitada.

## 2. Escopo

- `app.py`: versão corrigida, 42 linhas. Funções `criar_banco()` e `login()` e o bloco `__main__`.
- `evidence/app-vulneravel.py`: versão vulnerável, 48 linhas, usada como referência anterior.
- Ambiente: laboratório local, SQLite em memória (`:memory:`), dois usuários fictícios, entrada via `input()`. Sem rede, sem banco persistente e sem dados reais.
- Fora de escopo: execução durante esta análise, testes ativos, alteração de arquivos e análise de outros arquivos do projeto.
- Método: leitura comparativa do código, com rastreamento do caminho dos dados até a execução da consulta.

## 3. Evidências

### 3.1 Versão vulnerável

`evidence/app-vulneravel.py`, linhas 25 a 34:

```python
def login(conexao, usuario, senha):
    # VULNERAVEL: concatenação dos dados na consulta SQL
    consulta = (
        "SELECT usuario FROM usuarios "
        f"WHERE usuario = '{usuario}' AND senha = '{senha}'"
    )

    print("\\nConsulta montada:", consulta)

    return conexao.execute(consulta).fetchone()
```

O que observar: a linha 29 é uma f-string que coloca os dois parâmetros dentro de literais de texto. A linha 34 chama `execute()` com uma única string e sem tupla de parâmetros. A linha 32 imprime a consulta já montada, incluindo os valores digitados.

Confiança: confirmada, porque o trecho mostra a construção e a execução da consulta.

### 3.2 Versão corrigida

`app.py`, linhas 25 a 28:

```python
def login(conexao, usuario, senha):
    consulta = "SELECT usuario FROM usuarios WHERE usuario = ? AND senha = ?"

    return conexao.execute(consulta, (usuario, senha)).fetchone()
```

O que observar: dois marcadores `?` fora das aspas, estrutura constante e valores passados separadamente em tupla, na ordem `usuario` e depois `senha`.

Confiança: confirmada.

### 3.3 Comparação

- A diferença está apenas no bloco da função `login()`. `criar_banco()` e o bloco `__main__` são equivalentes nos dois arquivos.
- A versão vulnerável tem 48 linhas; a corrigida tem 42, porque a montagem em várias linhas e o `print` foram removidos.
- O `INSERT` de `criar_banco()` já usava `?` e uma lista de tuplas nas duas versões, portanto não é parte do problema.
- Não há mais f-string, concatenação com variáveis ou `.format()` na montagem de SQL em `app.py`.

## 4. Vulnerabilidades

### 4.1 V1 - Injeção de SQL em `login()` (corrigida na versão atual)

- Onde: `evidence/app-vulneravel.py`, linhas 27 a 34.
- Como os dados chegam ao uso perigoso: entrada do usuário por `input()` (linhas 40 e 41) passada para `login()`, inserida na consulta pela f-string da linha 29 e executada na linha 34 sem vínculo de parâmetros.
- Mecanismo: o valor digitado passa a fazer parte da frase SQL antes da interpretação. O SQLite não distingue comando de dado nesse ponto. Um apóstrofo no valor encerra a literal de texto e o que vem depois pode ser lido como estrutura SQL, permitindo alterar a condição de autenticação. Como a consulta seleciona apenas o campo `usuario`, o efeito imediato é retornar um usuário autenticado sem a senha correta.
- Classificação: CWE-89, Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection'). Classificação primária.
- Confiança: confirmada como defeito de construção. O efeito prático depende do que o atacante consegue fazer com a consulta, que aqui é limitada ao campo selecionado.

### 4.2 V2 - Exposição da senha no terminal (corrigida na versão atual)

- Onde: `evidence/app-vulneravel.py`, linha 32.
- O que acontece: o `print` mostra a consulta já montada, que inclui a senha digitada em texto claro. Não é injeção de SQL; é exposição de informação sensível.
- Classificação: exposição de informação sensível na saída. CWE-532 (Insertion of Sensitive Information into Log File) é pertinente quando essa saída é armazenada em log; neste código, o `print` escreve em stdout e não cria um arquivo de log.
- Status: corrigida em `app.py`, onde não há impressão da consulta.

### 4.3 V3 - Senha em texto puro (permanente, nas duas versões)

- Onde: `app.py` e `evidence/app-vulneravel.py`, linhas 7 a 20.
- O que acontece: a tabela guarda `senha TEXT` e o `INSERT` grava valores legíveis. A verificação também compara texto direto na consulta.
- Classificação: CWE-256, Plaintext Storage of a Password. Hash sem salt ou fraco seria outro caso, mas aqui o problema é a ausência de hash.
- Status: não corrigido, fora do escopo da alteração solicitada.

### 4.4 V4 - Credenciais fixas e fracas no código (permanente, nas duas versões)

- Onde: linhas 14 a 20, nas duas versões.
- O que acontece: `admin`/`senha-demo` e `visitante`/`visitante-demo` estão gravados no código.
- Classificação: CWE-798, Use of Hard-coded Credentials. Em laboratório com usuários fictícios é aceitável; como padrão, não é.
- Status: não corrigido.

### 4.5 V5 - Lacunas de acesso e operação (observações, sem classificação forçada)

- Não há limite de tentativas, bloqueio, sessão, token ou registro de auditoria na função `login()`.
- Não há tratamento de erro do banco.
- A função retorna a primeira linha correspondente e a tabela não tem restrição de unicidade em `usuario`; se houvesse nomes duplicados, a identidade retornada seria ambígua.
- Esses itens são falhas de projeto e operação, não injeção de SQL. Não classifiquei cada um com um CWE específico para não atribuir identificadores sem base.

### 4.6 Exposição no terminal versus armazenamento em arquivo de log

São riscos diferentes e não devem ser tratados como a mesma coisa:

- O `print` da linha 32 escreve na saída padrão, ou seja, no terminal da sessão. A exposição é para quem está olhando a sessão ou para qualquer processo que capture essa saída.
- Se a saída for redirecionada para um arquivo, a senha passa a ficar armazenada nesse arquivo. Nesse caso, o risco é de exposição em log, que pode persistir e ser lido por outras pessoas.
- O código não implementa log em arquivo: não há módulo de logging nem escrita em arquivo. A exposição em log depende do ambiente, do redirecionamento da saída ou de coleta de logs do sistema.
- O armazenamento de senha em texto puro no banco (V3) é um terceiro risco, independente do terminal e do log. Mesmo sem `print`, a senha continuaria legível no banco.

Em resumo: terminal é saída em tempo de execução; log é armazenamento que pode persistir; banco de texto puro é armazenamento da credencial. Cada um pede controle diferente.

### 4.7 MITRE ATT&CK

MITRE ATT&CK não foi mapeado para o cenário local. Não houve descrição de um ataque executado nem de comportamento de adversário a qualificar, e a análise é estática. Um mapeamento exigiria contexto de tática e técnica; sem esse contexto, forçar o encaixe seria inadequado. A classificação por CWE-89 permanece como referência da falha.

## 5. Impacto

**Versão vulnerável:**

- Autenticação: contorno da verificação de senha, com retornos de um usuário existente. Como a consulta devolve apenas `usuario`, o acesso direto a outros campos pelo mesmo `SELECT` é limitado.
- Dados: depende da estrutura da consulta e das permissões do banco. Com consultas que selecionam mais colunas ou com a mesma técnica em outros pontos do sistema, a leitura de dados não autorizados passa a ser viável. Alteração ou exclusão dependeria de permissões e do tipo de instrução.
- Credenciais: o `print` expõe a senha digitada no terminal ou em registro de sessão.
- Laboratório: usuários fictícios, banco em memória, execução local e sem rede. O impacto prático fica restrito à conta de demonstração e à demonstração do defeito. A pessoa que executa o programa já tem acesso local, então o cenário não representa exposição externa.
- Produção: o mesmo padrão, em um login com credenciais reais e exposição à internet, permite tomar contas e, dependendo da consulta e das permissões, acessar dados. Deixa de ser uma demonstração e passa a ser um incidente possível.

Nuances técnicas: o `execute()` do sqlite3 normalmente não aceita várias instruções separadas por ponto e vírgula, então o caminho clássico de "drop table" por enchimento costuma não funcionar por esse caminho. A alteração de condição e a leitura de dados continuam sendo o risco principal. Se o código evoluir para `executescript()` ou outro driver, esse limite pode desaparecer.

**Versão corrigida:**

- O contorno por alteração da estrutura da consulta deixa de funcionar, porque o valor é vinculado como dado e não reparsado como SQL.
- A exposição da senha no `print` também desaparece.
- Os riscos de armazenamento e de credenciais fixas permanecem iguais aos da versão vulnerável.

## 6. Probabilidade

**V1 - laboratório:** alta facilidade técnica, porque o problema está no código e qualquer valor com apóstrofo pode ser testado, sem necessidade de privilégios ou ferramentas especiais. A probabilidade de exploração é alta, mas o agente de ameaça é a própria pessoa que executa o programa localmente; isso reduz a relevância real do cenário, não a existência do defeito.

**V1 - produção:** condicional. Depende de o campo de login ser controlado por usuário externo, do sistema estar exposto e de não haver outra camada que bloqueie ou detecte a tentativa. Em um serviço público com login, a plausibilidade é alta. Em ambiente interno com acesso restrito e monitoramento, é menor, mas o defeito permanece.

**V2 - laboratório:** alta, se a saída for visível ou registrada a cada tentativa. Em produção: médio a alto, dependendo de quanto tempo a senha fica em terminal, log ou coleta de dados, e de quem tem acesso a esses registros.

**V3:** depende do acesso ao banco. Se o banco ou um backup vazar, a exposição das senhas é garantida. A probabilidade do vazamento é um problema separado e não foi analisada aqui.

**V4:** a presença é certa no código; o impacto depende de as credenciais serem reutilizadas em outro lugar.

## 7. Severidade

Classificação qualitativa, com justificativa dos fatores:

- **V1 em laboratório: baixa.** O impacto é limitado a usuários fictícios e a um ambiente isolado, mas a facilidade de exploração é alta. Severidade baixa por impacto, não por dificuldade.
- **V1 em produção: alta**, podendo ser crítica se houver dados sensíveis ou privilégios elevados no banco. O fator decisivo é o que a conta e o banco podem acessar, não apenas o defeito.
- **V2 em laboratório: baixa**, por ser saída local. Em produção: médio a alto, se a senha for retida em log acessível a terceiros.
- **V3 em laboratório: baixa**, por não haver dados reais. Em produção: alta a crítica, porque senhas reais legíveis podem permitir acesso a outros serviços por reutilização de credenciais.
- **V4 em laboratório: baixa.** Em produção: alta se as mesmas credenciais forem usadas.

Severidade não é prioridade absoluta. Um defeito de severidade alta em ambiente inacessível pode ser menos urgente que um defeito médio em um sistema exposto e usado. Não usei CVSS porque não houve avaliação de vetor e métricas; qualquer nota inventada seria frívola.

## 8. Correção recomendada

Correção aplicada em `app.py`, que é a correção de raiz para V1 e V2:

```python
def login(conexao, usuario, senha):
    consulta = "SELECT usuario FROM usuarios WHERE usuario = ? AND senha = ?"

    return conexao.execute(consulta, (usuario, senha)).fetchone()
```

Por que funciona: a estrutura SQL é fixa e é interpretada antes dos valores chegarem. Os marcadores `?` indicam posições de vínculo, e a tupla `(usuario, senha)` é entregue separadamente ao driver, que liga os valores após a interpretação. O valor não é reparsado como SQL, então um apóstrofo nele é tratado como caractere comum. A ordem da tupla corresponde aos marcadores. A remoção do `print` elimina a exposição da senha no terminal.

O que não fazer: montar a consulta com f-string, `%` ou `.format()` "só para escapar"; colocar `?` dentro de aspas; validar entrada como substituta da parametrização.

Recomendações adicionais, não aplicadas e fora do escopo da alteração:

- Armazenar senhas com hash lento e salt, como argon2, bcrypt ou scrypt, e verificar com a biblioteca correspondente. Consultar pelo usuário e comparar o hash, em vez de comparar senha diretamente na SQL.
- Remover ou externalizar as credenciais de demonstração; em teste, usar dados fictícios controlados pelo próprio ambiente.
- Adicionar limite de tentativas ou bloqueio, mensagem de erro genérica para não revelar se o usuário existe, e registro de auditoria sem segredos.
- Usar `getpass` para não exibir a senha digitada no terminal.
- Tratar erros do banco sem expor detalhes internos.
- Se algum dia precisar de identificador dinâmico, usar lista de permissão, porque parâmetro não serve para nome de tabela ou coluna.

## 9. Validação

- A análise estática não executou o programa nem testes de runtime. Ela leu o código e o caminho dos dados.
- A validação funcional foi realizada separadamente, em PowerShell, contra o `app.py` corrigido, com quatro casos: credenciais válidas, senha incorreta, valor com apóstrofo e valor com colchete. Os resultados foram: T1 login realizado; T2, T3 e T4 acesso negado.
- O detalhe dos casos, do ambiente e do comando está em `evidence/validacao-funcional.md`.
- Não foram executados: teste contra a versão vulnerável, outros casos especiais, comportamento em produção e testes de desempenho.

## 10. Riscos residuais

- Senhas em texto puro (CWE-256), nas duas versões. Se o banco vazar, todas as credenciais ficam legíveis. É o risco residual mais grave para produção.
- Credenciais fixas e fracas no código (CWE-798), linhas 14 a 20. Aceitável em laboratório, não em produção.
- Sem limite de tentativas, bloqueio, sessão, token ou auditoria na função `login()`.
- `input()` ecoa a senha digitada no terminal em ambientes normais. A remoção do `print` não resolve o eco durante a digitação; `getpass` resolve.
- Erros do banco não são tratados e podem exibir detalhes técnicos.
- A tabela não tem restrição de unicidade em `usuario`, e a função usa `fetchone()`; nomes duplicados tornam a identidade retornada ambígua.
- A correção cobre apenas essa consulta. Outro trecho que volte a montar SQL por interpolação reintroduziria o problema, e não há varredura automatizada ou verificação em pipeline para detectar isso.
- O banco em memória não persiste dados, o que reduz exposição, mas também significa que o laboratório não representa um banco real com usuários e senhas.
- A versão corrigida mantém a comparação de senha em texto puro dentro da SQL. Para o laboratório, é aceitável; para produção, não é o padrão recomendado.
- A exposição em terminal, se a saída for redirecionada para um arquivo de log, pode persistir; isso depende do ambiente e não é controlado pelo código.
