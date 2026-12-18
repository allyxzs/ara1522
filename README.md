# ARA 1522 — Condominium Rules Guide

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1522 logo" width="124">

> Every window has a rule — know the warning, the fine and the appeal path.

Local, private and trilingual (EN/PT/ES). The server binds only to `127.0.0.1:15220`, uses only the standard library, and sends nothing anywhere.

## What it does

A building-facade guide to condominium rules: match incidents to the rule, see warnings before a fine, estimate exposure and plan an appeal. Private and offline.

- Condominium rules and fines explainer.
- Score, indicators, item-by-item status, warnings and next steps — computed locally from your JSON.
- Interface: building facade grid (dark premium dashboard, accent `#fbbf24`), complete in EN/PT/ES.

## Demo (deterministic, offline)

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

## Screenshot

![print](assets/print.png)

## Chart

![grafico](assets/grafico.svg)

## How to run

```sh
./bin/ara1522 demo
./bin/ara1522 explain exemplo/regras.json
./bin/ara1522 grafico assets/grafico.svg   # TypeScript: grafico prints to stdout
./bin/ara1522 serve   # http://127.0.0.1:15220
make check
```

The web interface is complete in English, Portuguese and Spanish: visible EN/PT/ES selector, preference saved in `localStorage`, English by default. CLI accepts `--lang en|pt|es`.

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1522","porta":15220}`
- `GET /api/demo` → deterministic demo result as JSON
- `POST /api/explain` → analyze your JSON (same shape as `exemplo/regras.json`)

## Tests

```sh
make check   # tests + deterministic chart diff + demo + example
```

Tests cover the core logic, the three i18n dictionaries (same key set), the selector/localStorage/English default, the three READMEs linking to each other, and the HTTP API.

## Privacy

Everything runs on your machine. No accounts, no telemetry, no CDN, no external network calls. Your data never leaves `127.0.0.1`.

## Honest limits

Honest limits: an explainer based on the rules and values you enter, not legal advice. Real fines, warnings and appeal deadlines come from your condominium convention, internal rules and applicable law — read those documents and consult a qualified professional before paying or contesting a fine.

## License

MIT — see [LICENSE](LICENSE). Part of the ARA family (15xx Justice, Rights & Society).
