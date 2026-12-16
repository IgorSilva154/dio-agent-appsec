# Skills do DIO Agent

## O que é uma skill

Uma **skill** é um guia passo a passo que ensina o agente a executar uma tarefa específica bem feita. Em vez de deixar o agente improvisar, a skill dá um processo claro a seguir.

Cada skill fica em uma pasta com um arquivo `SKILL.md`, no formato do padrão aberto de skills para agentes. O que faz o DIO Agent usar a skill é o registro dela no `AGENTS.md`.

## Como o agente usa as skills

O estudante não precisa "chamar" a skill. Basta conversar de forma natural. O agente identifica a necessidade e aplica a skill certa por trás dos panos.

Por exemplo, se o estudante diz "não sei por onde começar", o agente usa a skill de plano de estudos.

A lista oficial de skills, com quando usar cada uma, fica na seção **Skills** do [`AGENTS.md`](../AGENTS.md).

## Skills documentadas

Esta página é um índice de documentação. O procedimento de cada skill está no seu `SKILL.md`, e a lista oficial de quando usar fica na seção **Skills** do `AGENTS.md`.

| Skill | Documento | Para que serve |
|-------|-----------|----------------|
| Plano de estudos | `skills/study-plan/SKILL.md` | Organiza o que estudar, em que ordem e em quanto tempo |
| Destravar desafio | `skills/unblock-challenge/SKILL.md` | Conduz até a solução de um desafio sem entregar a resposta pronta |
| Explicar conceito | `skills/explain-concept/SKILL.md` | Explica conceitos de forma simples, com analogias e exemplos |
| Pesquisa na web | `skills/web-search/SKILL.md` | Responde dúvidas atuais com fontes citadas |
| Revisão de portfólio | `skills/portfolio-review/SKILL.md` | Dá feedback sobre portfólio e GitHub antes de processos seletivos |
| Caminho AI Builder | `skills/ai-builder-path/SKILL.md` | Ajuda a escolher o próximo passo na Carreira AI Builder |
| Análise de vulnerabilidades | `skills/vulnerability-analysis/SKILL.md` | Orienta revisão de segurança com evidência, classificação de riscos, correção e validação |

## Como criar uma nova skill

1. Crie uma pasta dentro de `skills/` com um nome curto em inglês (ex.: `study-plan`).
2. Adicione um arquivo `SKILL.md` com o cabeçalho (`name`, igual ao nome da pasta, e `description`, que diz quando usar a skill) e o processo passo a passo. Use as skills existentes como modelo.
3. Registre a skill em dois lugares: na tabela da seção **Skills** do `AGENTS.md`, para o agente saber quando usá-la, e na tabela de skills do `README.md`, para o estudante saber que ela existe.

Mantenha a skill curta e direta. Ela é lida pelo agente a cada uso, então cada linha a mais custa tokens.
