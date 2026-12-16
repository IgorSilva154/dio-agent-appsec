# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Nesta evolução, o agente também atua como **mentor de segurança de aplicações (AppSec)**: conduz análises com evidências, classifica vulnerabilidades e riscos, explica correções e orienta a validação, sempre em ambientes próprios ou autorizados.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa código e configuração com evidências, classifica riscos e orienta correção e validação | "Revise a segurança deste código." |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.


---

## 🛡️ Especialização AppSec

### Objetivo

A skill `vulnerability-analysis` especializa o DIO Agent como mentor de análise de vulnerabilidades. O processo exige contexto e autorização, identifica evidências no código ou configuração, classifica a falha, avalia impacto, probabilidade e severidade, recomenda correção e orienta a validação.

### Arquivos criados e modificados

| Arquivo | Alteração |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Skill operacional com processo de análise em dez etapas e relatório padronizado |
| `skills/vulnerability-analysis/README.md` | Documentação da skill para pessoas |
| `agent/knowledge/security-basics.md` | Conceitos de vulnerabilidade, ameaça, risco, CIA, CWE, OWASP, ATT&CK, menor privilégio e SQL Injection |
| `agent/persona.md` | Inclusão da atuação como mentor de AppSec |
| `AGENTS.md` | Registro da base de conhecimento e da nova skill |
| `skills/README.md` | Índice de skills atualizado |
| `app.py` | Exemplo corrigido com consulta parametrizada |
| `evidence/app-vulneravel.py` | Versão vulnerável original preservada para comparação |
| `evidence/analise-comparativa-appsec.md` | Relatório técnico comparativo |
| `evidence/validacao-funcional.md` | Registro dos quatro testes funcionais |

### Como a análise funciona

A skill orienta o agente a:

1. Confirmar autorização, ativo, ambiente e escopo.
2. Perguntar o contexto que falta antes de recomendar comandos.
3. Rastrear dados até o ponto de uso e apontar evidências com arquivo e linha.
4. Classificar com CWE e OWASP quando pertinente; mapear MITRE ATT&CK somente se houver correspondência contextual.
5. Justificar impacto, probabilidade e severidade, separando laboratório e produção.
6. Recomendar correção de causa raiz, orientar testes de regressão e registrar riscos residuais.

A skill prioriza análise estática e ações defensivas. Não permite inventar vulnerabilidades, executar testes fora de escopo ou alterar arquivos sem autorização.

### Demonstração: SQL Injection antes e depois

O laboratório usa SQLite em memória e contas fictícias. Na versão vulnerável, a função `login()` interpolava usuário e senha diretamente na consulta. A classificação foi CWE-89.

Na versão corrigida, a consulta possui estrutura fixa e vincula os valores separadamente:

```python
consulta = "SELECT usuario FROM usuarios WHERE usuario = ? AND senha = ?"
return conexao.execute(consulta, (usuario, senha)).fetchone()
```

Também foi removido o `print` da consulta montada, que expunha a senha na saída do terminal.

### Testes funcionais registrados

| Caso | Resultado observado |
|---|---|
| `admin` / `senha-demo` | Login realizado |
| `admin` / `senha` | Acesso negado |
| usuário com apóstrofo / senha incorreta | Acesso negado |
| usuário com colchete / senha diferente | Acesso negado |

Os detalhes do ambiente, entradas e resultados estão em [evidence/validacao-funcional.md](evidence/validacao-funcional.md). A comparação e as classificações estão em [evidence/analise-comparativa-appsec.md](evidence/analise-comparativa-appsec.md).

### Testes da especialização

- **Análise de código:** o agente identificou SQL Injection na versão vulnerável e confirmou a parametrização na versão corrigida.
- **Cenário Ubuntu:** antes de recomendar comandos, o agente perguntou sobre propriedade, autorização e limite das ações permitidas.
- **Código corrigido:** o agente informou que não encontrou evidência de SQL Injection e distinguiu os riscos secundários.

### Riscos residuais e limitações

O laboratório contém credenciais fictícias e banco em memória. As senhas permanecem em texto puro e as credenciais são fixas no código, o que não deve ser reproduzido em produção. Não foi aplicado CVSS nem mapeada técnica MITRE ATT&CK para o cenário local. Não foram incluídas capturas de tela nesta versão; as evidências disponíveis são os relatórios documentais e o código de referência.

### Como executar

Abra a pasta que contém `AGENTS.md` em um harness compatível e inicie a conversa. Para usar o Hermes, consulte a [documentação oficial](https://hermes-agent.nousresearch.com/docs/). A skill é selecionada pelo DIO Agent conforme o pedido; não é necessário chamá-la manualmente.

Arquivos principais:
- [Skill operacional](skills/vulnerability-analysis/SKILL.md)
- [Documentação da skill](skills/vulnerability-analysis/README.md)
- [Base de conhecimento](agent/knowledge/security-basics.md)
- [Código corrigido](app.py)
- [Versão vulnerável preservada](evidence/app-vulneravel.py)

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent-appsec/
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── app.py
├── agent/
│   ├── persona.md
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md
├── skills/
│   ├── README.md
│   ├── [seis skills originais]
│   └── vulnerability-analysis/
│       ├── SKILL.md
│       └── README.md
├── evidence/
│   ├── app-vulneravel.py
│   ├── analise-comparativa-appsec.md
│   └── validacao-funcional.md
└── docs/
    ├── glossary.md
    └── youcom-mcp.md
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
