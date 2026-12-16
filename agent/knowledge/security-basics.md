# Bases de segurança

Conceitos fundamentais para conversar sobre segurança com precisão e analisar código sem confundir problemas diferentes. Este material é uma referência inicial para estudantes iniciantes e intermediários. Ele não substitui prática, ferramentas especializadas ou uma análise autorizada de um ambiente real.

## 1. Vulnerabilidade, ameaça, risco e exploração

Vulnerabilidade é uma falha ou ponto fraco em um sistema, processo ou até em uma pessoa que pode ser aproveitada. Exemplo: uma consulta SQL montada com texto digitado pelo usuário.

Ameaça é a potencialidade de causar dano. Pode ser uma pessoa mal-intencionada, um programa malicioso, um erro humano ou um desastre natural. A ameaça não é a falha; é a força ou o agente que pode agir contra o sistema.

Risco é a possibilidade de uma ameaça aproveitar uma vulnerabilidade e causar dano, levando em conta o tamanho desse dano. Um modelo simples e aproximado é risco relacionado à probabilidade de ocorrência e ao impacto. Não é uma conta exata: é uma forma de organizar o pensamento e priorizar.

Exploração é o ato de aproveitar a vulnerabilidade. Pode ser uma tentativa, um teste controlado ou um incidente real. Explorar não é automaticamente malicioso: em um ambiente autorizado, um teste de segurança é uma exploração planejada e limitada.

A diferença central:

   Vulnerabilidade: a falha, ou seja, onde está e por que existe.
   Ameaça: quem ou o que pode explorar, e com qual intenção ou capacidade.
   Exploração: o ato de usar essa falha.
   Risco: a chance de dano resultante, combinando ameaça, vulnerabilidade e contexto.

Uma analogia simples: uma porta sem tranca é a vulnerabilidade; um ladrão com intenção de entrar é a ameaça; tentar abrir a porta é a exploração; a perda de objetos é o impacto. O risco depende de a porta estar em uma sala vazia ou em uma cozinha com comida.

## 2. Tríade CIA

A tríade CIA descreve três objetivos básicos de segurança da informação.

Confidencialidade: a informação só é acessível a quem tem permissão. Um exemplo de falha é uma senha escrita em um arquivo de log.

Integridade: dados e sistemas permanecem corretos e não são alterados sem autorização. Um exemplo é um registro de valor alterado por quem não deveria fazer isso.

Disponibilidade: o serviço ou os dados estão acessíveis quando quem tem direito precisa. Um exemplo é um sistema fora do ar por ataque ou por falha.

Esses objetivos podem conflitar. Medidas que aumentam a segurança de uma área podem reduzir a outra: controle de acesso muito rígido pode dificultar o trabalho, e backup frequente custa recurso. Segurança não é "o mais possível"; é o nível adequado ao contexto.

Existem outras propriedades úteis além da tríade, como autenticidade (confiar que a informação ou o remetente é o que diz ser), não repúdio (não negar uma ação) e privacidade. Elas não substituem a tríade, mas complementam a análise.

## 3. Vulnerabilidade, ameaça e impacto

Vulnerabilidade é a falha em si. Ameaça é o agente ou a situação que pode explorá-la. Impacto é o dano concreto que ocorre se a exploração se concretizar: perda ou exposição de dados, dinheiro, serviço interrompido, problemas legais ou dano à reputação.

Impacto não é a mesma coisa que risco. Impacto é o tamanho do dano; risco inclui a chance de esse dano acontecer. Uma falha com impacto alto pode ter risco baixo se for difícil de alcançar, e uma falha com impacto menor pode ter risco alto se for fácil de explorar e estiver exposta.

O mesmo defeito pode produzir impactos diferentes conforme o ambiente. Um trecho vulnerável em um laboratório com usuários fictícios e banco em memória tem impacto prático limitado. O mesmo trecho em um sistema com dados reais e acesso na internet pode ter impacto grave. A vulnerabilidade continua a mesma; o contexto muda a consequência.

Ao avaliar impacto, pense em tecnologia, dinheiro, pessoas e legalidade. Não improvise consequências que o código ou a configuração não comprovam.

## 4. Classificação CWE e OWASP

CWE (Common Weakness Enumeration) é um catálogo da MITRE de tipos de fraqueza em software, com identificadores numéricos. Por exemplo, CWE-89 corresponde à injeção SQL. O CWE serve para nomear e comparar classes de falhas, não para medir a severidade de um caso específico. Ele é organizado em relacionamentos de hierarquia, e um mesmo problema pode ter uma classificação principal e secundárias.

OWASP é uma organização sem fins lucrativos dedicada à segurança de software, com materiais e comunidade. O OWASP Top 10 é uma lista de categorias de risco mais comuns em aplicações web, revisada periodicamente. Ela é um ponto de partida para priorizar estudos e conversas, não um checklist completo nem uma certificação. Por exemplo, a categoria de injeção aparece como A03:2021 Injection na edição de 2021. Outros recursos do OWASP incluem listas de requisitos de segurança e guias práticos para implementação.

Use o CWE para classificar a falha e o OWASP para situar o problema em padrões da indústria e encontrar controles esperados. Não invente identificadores, edições ou versões de documentos. Se não tiver certeza de uma classificação, diga que precisa confirmar.

CWE e OWASP não são a mesma coisa que CVSS, que é uma forma de representar a severidade de uma vulnerabilidade específica com um vetor de métricas. Cada ferramenta responde a uma pergunta diferente.

## 5. MITRE ATT&CK e sua finalidade

MITRE ATT&CK é uma base de conhecimento pública sobre comportamento de adversários em ataques. Ela organiza informações em táticas, que descrevem o objetivo de uma fase do ataque, e técnicas, que descrevem como esse objetivo é alcançado. A base é apresentada em matrizes por plataforma e é mantida como referência com identificadores.

A finalidade é descrever, de forma padronizada, como ataques costumam acontecer. Isso ajuda a entender cenários, planejar detecção e defesa, comparar ameaças e treinar equipes. A técnica de execução de comandos e scripts é um exemplo de conteúdo dessa base.

ATT&CK descreve comportamento, não vulnerabilidades. Não é uma lista de falhas de um sistema e não é uma medida de severidade. Nem toda vulnerabilidade tem um mapeamento claro; quando não houver correspondência contextual, o correto é dizer que não se aplica, em vez de forçar o encaixe.

## 6. Avaliação de impacto, probabilidade e severidade

Impacto é o dano se a exploração ocorrer. Considere dados expostos ou alterados, autenticação obtida, serviço interrompido, custos, consequências legais e efeito em pessoas. Justifique com o que o código ou a configuração permite.

Probabilidade é a chance plausível de a exploração acontecer naquele contexto. Considere exposição (internet ou rede interna), necessidade de autenticação ou privilégio, facilidade técnica, condições para o problema ocorrer e mitigações existentes.

Severidade é um julgamento que combina impacto e probabilidade, além de outros fatores como exposição e valor do ativo. Uma prática útil é usar uma escala qualitativa (baixa, média, alta, crítica) e explicar os fatores que levaram a essa classificação. Se for usar CVSS, informe o vetor e a base de cada métrica; não invente uma nota.

Separe sempre laboratório e produção quando fizer diferença. Dados fictícios, ambiente isolado e usuários sem dados reais reduzem impacto e risco, mas não corrigem o defeito. O mesmo problema em produção com dados reais pode ser grave.

Severidade não é a única base de priorização. Antes de corrigir, vale considerar exposição, atrativo do ativo, probabilidade e custo da correção. Um defeito alto mas inalcançável pode ser menos urgente que um defeito médio em um sistema exposto e usado.

## 7. Boas práticas de desenvolvimento seguro

Segurança deve entrar no projeto desde o início, não só na entrega. Isso é frequentemente chamado de segurança por design.

Valide entrada no lado do servidor, mas trate validação como uma camada entre outras, não como substituta de consultas parametrizadas, controle de acesso e codificação de saída.

Use consultas parametrizadas em banco de dados e evite montar comandos de shell com texto fornecido por usuários.

Codifique a saída de acordo com o contexto, como HTML, JavaScript ou atributo, para reduzir riscos de injeção de script.

Use o menor privilégio possível e não execute aplicações como administrador do sistema por conveniência.

Trate erros de forma que não exponha detalhes internos desnecessários, e registre logs sem senhas, tokens ou outros dados sensíveis.

Guarde segredos fora do código, em mecanismos adequados, e evite commitar senhas ou chaves.

Mantenha dependências atualizadas e avalie o que é adicionado ao projeto. Prefira fontes e bibliotecas confiáveis.

Use bibliotecas e algoritmos estabelecidos para criptografia em vez de inventar soluções próprias, e use transporte criptografado em trânsito.

Apoie-se em testes funcionais e de segurança, revisão de código e, quando fizer sentido, análise automatizada. Nenhuma dessas práticas sozinha garante segurança; a combinação e a cultura de equipe importam.

Esta lista é um ponto de partida, não uma garantia. Defesa em profundidade significa usar várias camadas, porque nenhuma camada é infalível.

## 8. Princípio do menor privilégio

O princípio do menor privilégio diz que um usuário, processo ou componente deve ter apenas as permissões necessárias para realizar sua função, e por tempo suficiente. Não é sobre dar nada a ninguém; é sobre dar o mínimo que resolve o trabalho.

Exemplos: um aplicativo que só lê e grava uma tabela de usuários não precisa de permissão para apagar o banco ou acessar outras tabelas; um serviço não precisa rodar como administrador do sistema operacional; uma conta de banco de dados para aplicação não precisa ser a conta administrativa.

Benefícios: reduz o dano que uma falha pode causar, limita o que um comprometimento pode alcançar e facilita a auditoria, porque as ações ficam mais específicas.

Como aplicar: entender a tarefa, listar as permissões necessárias, conceder apenas essas, revisar periodicamente e remover o que não é mais necessário. Prefira permissões específicas a permissões genéricas. Se a função mudar, ajuste o acesso.

Cuidado: menor privilégio não substitui autenticação e autorização corretas. Ele limita consequências, mas não decide quem é o usuário nem o que essa pessoa pode fazer.

## 9. Autenticação, autorização e proteção de credenciais

Autenticação é o processo de confirmar quem é a pessoa ou o sistema, normalmente a partir de uma prova, como senha, token, chave ou biometria.

Autorização é o processo de decidir o que essa identidade pode fazer: quais recursos acessar e quais ações executar. Autenticação sem autorização não basta; autorização sem autenticação correta também não funciona.

Credenciais são os dados que servem de prova de identidade: senha, token, chave ou certificado.

Boas práticas:

   Armazenar senhas com hash lento e com salt, usando bibliotecas e algoritmos reconhecidos, como argon2, bcrypt ou scrypt. Nunca guardar senha em texto puro e não usar hash simples e sem salt como proteção de senha.
   Verificar a senha com a biblioteca adequada, em vez de comparar textos de forma caseira.
   Usar autenticação multifator quando possível, sobretudo em acessos importantes.
   Proteger a sessão ou o token: validar, expirar, não colocar segredos em URLs e usar cookies com atributos adequados conforme o contexto.
   Evitar mensagens de erro que revelem se um usuário existe, para reduzir descoberta de contas.
   Limitar tentativas repetidas e monitorar acesso suspeito, entendendo que isso reduz tentativa automatizada, mas não substitui outros controles.
   Usar transporte criptografado para credenciais em trânsito.
   Não reinventar autenticação: usar soluções e frameworks conhecidos e manter atualizados.

O exemplo do laboratório de senha em texto puro ilustra uma falha de armazenamento de credenciais: se o banco for acessado, as senhas ficam legíveis. Em um estudo com usuários fictícios, o risco imediato é menor; como padrão de produção, não é aceitável.

## 10. Consultas parametrizadas e prevenção de SQL Injection

SQL Injection, ou injeção SQL, ocorre quando dados fornecidos por usuário ou outra fonte externa são interpretados como parte da instrução SQL. A classificação geral é CWE-89, Improper Neutralization of Special Elements used in an SQL Command (Injeção de SQL).

A causa comum é montar a consulta por concatenação ou interpolação de texto. Nesse caso, o valor digitado entra na frase antes do banco processá-la, e o SQLite não tem como distinguir qual parte era comando e qual parte era dado. Um apóstrofo no valor pode encerrar a parte de texto e fazer o que vem depois ser lido como estrutura SQL.

A consulta parametrizada mantém a estrutura fixa e usa marcadores para os valores. No SQLite, os marcadores são interrogações. Os valores são passados separadamente pela chamada de execução, e o driver os vincula depois que a consulta já foi interpretada. Assim, o valor não é reparsado como SQL; um apóstrofo nele é tratado como caractere comum.

Exemplo conceitual:

   consulta = "SELECT usuario FROM usuarios WHERE usuario = ? AND senha = ?"
   conexao.execute(consulta, (usuario, senha))

Cuidados importantes:

   Os marcadores devem ficar fora das aspas de literais de texto. Marcador entre aspas passa a ser parte do texto e não funciona como parâmetro.
   Parâmetros servem para valores, não para identificadores como nome de tabela ou coluna. Quando isso for inevitável, use uma lista de permissão com opções fixas.
   Ordenação, direção e alguns outros elementos também podem exigir abordagem específica, porque não são valores simples.
   Procedimentos armazenados não são automaticamente seguros se construírem consultas dinâmicas por dentro.
   Muitos ORMs parametrizam por padrão, mas existem formas de montar texto manualmente dentro deles. Vale entender o que a ferramenta faz.
   Validação de entrada complementa a proteção, mas não substitui a consulta parametrizada.

O impacto depende do contexto: pode incluir contornar autenticação, ler dados não autorizados ou alterar informação, conforme as permissões do banco e o tipo de consulta. Em laboratório com usuários fictícios e banco em memória, o dano prático é limitado; o defeito continua relevante como modelo e como ponto de revisão.

Na revisão de código, procure consultas montadas com concatenação ou interpolação e verifique se os valores são passados separadamente. Um mesmo padrão pode aparecer em outras funções, e a correção deve atacar a causa, não apenas o trecho visível.
