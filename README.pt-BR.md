# ARA 1522 — Guia de Regras do Condomínio

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1522 logo" width="124">

> Every window has a rule — know the warning, the fine and the appeal path.

Local, privado e trilíngue (EN/PT/ES). O servidor escuta só em `127.0.0.1:15220`, usa apenas a biblioteca padrão e não envia nada para fora.

## O que faz

Um guia em forma de fachada para as regras do condomínio: cruze ocorrências com a regra, veja advertências antes da multa, estime a exposição e planeje um recurso. Privado e offline.

- Condominium rules and fines explainer.
- Score, indicators, item-by-item status, warnings and next steps — computed locally from your JSON.
- Interface: building facade grid (dark premium dashboard, accent `#fbbf24`), complete in EN/PT/ES.

## Demonstração (determinística, offline)

Input: [`exemplo/regras.json`](exemplo/regras.json) — fixed fictional data, reference date fixed, fully offline.

```json
{
  "agent": "ara1522",
  "score": 40.0,
  "metrics": [
    {
      "label": "rules",
      "value": 3
    },
    {
      "label": "incidents",
      "value": 6
    },
    {
      "label": "fineable",
      "value": 2
    },
    {
      "label": "estimated_fines",
      "value": 500.0
    },
    {
      "label": "risk",
      "value": 60.0
    }
  ],
  "items": [
    {
      "title": "noise",
      "detail": "2 incident(s) · 1 warning(s) before fine · 1 fineable · estimated 300.00",
      "status": "fine_s",
      "value": 100
    },
    {
      "title": "parking",
      "detail": "1 incident(s) · 0 warning(s) before fine · 1 fineable · estimated 200.00",
      "status": "fine_s",
      "value": 66.66666666666667
    },
    {
      "title": "pool",
      "detail": "3 incident(s) · no matching rule entered",
      "status": "unknown_s",
      "value": 30
    }
  ],
  "warnings": [
    "repeat_incident",
    "unknown_topic",
    "check_bylaws",
    "appeal_window"
  ],
  "steps": [
    "read_bylaws",
    "document_facts",
    "talk_admin",
    "appeal_in_writing"
  ]
}
```

## Captura de tela

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Como rodar

```sh
./bin/ara1522 demo
./bin/ara1522 explain exemplo/regras.json
./bin/ara1522 grafico assets/grafico.svg   # TypeScript: grafico imprime no stdout
./bin/ara1522 serve   # http://127.0.0.1:15220
make check
```

A interface web é completa em inglês, português e espanhol: seletor EN/PT/ES visível, preferência salva em `localStorage`, inglês como padrão. A CLI aceita `--lang en|pt|es`.

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1522","porta":15220}`
- `GET /api/demo` → resultado determinístico da demo em JSON
- `POST /api/explain` → analisa o seu JSON (mesmo formato de `exemplo/regras.json`)

## Testes

```sh
make check   # testes + diff do gráfico determinístico + demo + exemplo
```

Os testes cobrem o núcleo, os três dicionários i18n (mesmo conjunto de chaves), seletor/localStorage/inglês padrão, os três READMEs se linkando e a API HTTP.

## Privacidade

Tudo roda na sua máquina. Sem contas, sem telemetria, sem CDN, sem chamadas de rede externas. Seus dados nunca saem de `127.0.0.1`.

## Limites honestos

Limites honestos: explicador a partir das regras e valores que você informa, não é aconselhamento jurídico. Multas, advertências e prazos de recurso reais vêm da convenção, do regimento interno e da lei aplicável — leia esses documentos e consulte um profissional qualificado antes de pagar ou contestar uma multa.

## Licença

MIT — veja [LICENSE](LICENSE). Parte da família ARA (15xx Justiça, Direitos & Sociedade).
