---
type: procedure
title: Colaboração com modelos
description: Como múltiplos agentes de IA contribuem para a base com autoria rastreável.
tags: [agentes, ia, colaboracao, autoria]
timestamp: 2026-11-30
related:
  - ../../AGENTS.md
  - 01_manual-git.md
---

# Colaboração com modelos

> Pule se nenhum agente de IA escreve na sua base. Importa quando **um ou mais modelos**
> (Claude, Codex, etc.) contribuem — e você quer saber quem produziu o quê.

## Protocolo de identificação de modelo

Toda contribuição feita por um agente declara o modelo em três camadas:

1. **Trailer no commit:**
   ```
   Co-Authored-By: Claude Opus 4.8 <noreply@anthropic.com>
   ```
2. **Seção "Modelo / Agente" no corpo da PR** (ver
   [PULL_REQUEST_TEMPLATE](../../.github/PULL_REQUEST_TEMPLATE.md)).
3. **Prefixo de branch** opcional: `claude/*`, `codex/*`, `<agente>/*`.

## Por que

- dá rastro de autoria quando vários agentes editam a mesma base;
- evita colisão de branch entre agentes que trabalham em paralelo;
- ajuda na revisão: você sabe que lente produziu cada mudança.

## Registro vivo

Mantenha abaixo a lista de agentes que interagem com esta KB e como.

| Agente | Modelo / versão | Prefixo de branch | Papel |
| --- | --- | --- | --- |
| <ex.: Claude> | <claude-opus-4-8> | `claude/*` | <edição, ingestão, revisão> |
| <ex.: Codex> | <gpt-5> | `codex/*` | <...> |

## Instrução compartilhada, não chat pessoal

Quando cada pessoa monta o próprio agente, com as próprias instruções e conexões, o
conhecimento de "como fazer" fica preso na máquina de quem fez: ninguém consegue depurar,
reproduzir ou melhorar. É o **imposto de configuração** pago a cada novo membro.

Nesta base, a instrução para agentes é um ativo compartilhado:

- o [AGENTS.md](../../AGENTS.md) e os templates em `projeto/templates/` dizem **como** o
  trabalho é feito, em Markdown, versionado como qualquer outra nota;
- a mudança nessa instrução passa pelo mesmo caminho do conteúdo: branch, PR, revisão;
- o agente trabalha **no repositório**, com o contexto que todos veem, e não a partir de um
  chat que só o operador enxerga.

Assim uma pessoa nova, ou um agente novo, encontra o fluxo pronto em vez de reconstruí-lo.
Quando um fluxo amadurece a ponto de ter gatilho próprio e critério de verificação, ele deixa
de ser instrução e vira movimento do [sistema operacional](04_sistema-operacional.md).

## Regras de trabalho dos agentes

As regras detalhadas (ordem de leitura, hierarquia de confiança, saída mínima de uma
ingestão) vivem no [AGENTS.md](../../AGENTS.md) na raiz do repo.

Cada sessão usa um ritual leve de **check-in e checkout**. O agente começa pelo estado e
fontes canônicas; termina atualizando destinos, estado, log/handoff e deixando uma PR
revisável. O objetivo é permitir continuidade sem depender da memória do chat anterior.

## Referência externa

A distinção entre instrução pessoal e sistema compartilhado, e o custo de cada um montar o
seu, está desenvolvida em *A new shape for work* (Notion, 2026):
<https://www.notion.com/a-new-shape-for-work>. É um texto de fornecedor; esta base adota as
ideias, não a terminologia nem a plataforma.
