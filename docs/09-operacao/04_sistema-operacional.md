---
type: procedure
title: Sistema operacional do projeto
description: Como conversas, materiais e decisões viram contexto acumulativo na base.
tags: [operacao, ingestao, fluxo, projeto]
timestamp: 2026-11-30
related:
  - 05_ingestao-de-calls.md
  - ../../projeto/README.md
  - 02_separacao-de-camadas.md
---

# Sistema operacional do projeto

> Ative isto se a sua KB **ingere material vivo** — calls, transcrições, decisões em
> andamento. Ele transforma entrada bruta em conhecimento consolidado, sem perder
> proveniência. A estrutura mora em [`projeto/`](../../projeto/).

## Fluxo principal

```text
entrada → fonte bruta → nota derivada → decisão → backlog
       → atualização canônica → validação → log → handoff
```

## Estados de uma entrada

| Estado | Significado | Próximo movimento |
| --- | --- | --- |
| recebido | material chegou ao projeto | identificar origem e destino |
| preservado | fonte bruta salva sem interpretação | criar nota derivada |
| sintetizado | decisões, dúvidas e ações extraídas | validar com responsáveis |
| decidido | uma orientação foi aprovada | atualizar fonte canônica |
| promovido | mudança entrou na camada canônica | revisar derivados |
| concluído | validações, log e handoff feitos | fechar ou acompanhar |

## Tipos de registro (pastas em `projeto/`)

- `inbox/` — materiais recém-chegados, ainda sem tratamento;
- `transcricoes/` — fala bruta + nota derivada de cada call;
- `decisoes/` — escolhas explícitas com contexto e consequência;
- `backlog/` — fila viva de próximos movimentos;
- `logs/` — o que ocorreu em cada ciclo de trabalho;
- `handoffs/` — estado suficiente para outra pessoa ou agente continuar;
- `templates/` — estruturas reutilizáveis.

## Gatilhos: o que aciona cada movimento

Conversar com um agente é um gatilho **manual**. Um fluxo só vira sistema quando parte dos
movimentos passa a ser acionada por **agenda** ou por **evento**, sem depender de alguém
lembrar. Declare o gatilho de cada movimento recorrente:

| Gatilho | Exemplo nesta base | Onde se configura |
| --- | --- | --- |
| manual | check-in e checkout de sessão; ingestão de uma call | ritual do mantenedor ou do agente |
| agendado | revisão do `STATE.md`; varredura de frentes sem movimento | cron, tarefa agendada, rotina de agente |
| evento | auditoria (`scripts/audit-kb.py`) ao abrir PR; handoff ao fechar um ciclo | CI do repositório, hook, webhook |

Comece com tudo manual. Promova um movimento a agendado ou evento quando ele for
**recorrente, verificável e com requisitos estáveis**; o que ainda muda a cada rodada
continua manual. Automação de efeito externo (publicar, enviar, gastar) continua sob gate
humano, seja qual for o gatilho.

## Apodrecimento de contexto

O inimigo de uma base viva não é a falta de conteúdo, é o conteúdo **desatualizado ou no
lugar errado**: uma decisão revertida que continua escrita como vigente, um status de frente
que ninguém tocou há meses, um link que aponta para o rascunho e não para a versão
promovida. Para um agente, contexto podre é pior do que ausência, porque ele age com
confiança sobre algo falso.

Defesas desta base, em ordem de custo:

- `timestamp` e `status` honestos em cada nota; a auditoria avisa sobre notas sem
  revisão há muito tempo (`python3 scripts/audit-kb.py --stale-days 180`);
- a seção **Sem movimento** do `STATE.md`, que nomeia o que parou e o que se espera;
- no fechamento de ciclo, revisar os derivados de toda fonte canônica alterada;
- quando o volume justificar, um movimento **agendado** de revisão, feito por pessoa ou
  agente, que proponha arquivar ou atualizar o que envelheceu, sempre via PR.

## Convenção de nomes

- calls: `AAAA-MM-DD_call-participantes_assunto.md`
- decisões: `AAAA-MM-DD_assunto.md`
- logs: `AAAA-MM-DD.md`
- handoffs: `AAAA-MM-DD_origem-para-destino_assunto.md`

## Fechamento de ciclo

Antes de concluir uma rodada de trabalho:

- verificar links e alterações pendentes;
- atualizar itens do backlog;
- atualizar `STATE.md` quando direção, gate, risco ou estado de frente mudou;
- registrar o resultado no log do dia;
- deixar handoff com estado, decisões, pendências e próximo movimento;
- abrir PR com escopo e validação explícitos.

Para o detalhe de ingestão de uma call, veja [ingestão de calls](05_ingestao-de-calls.md).
