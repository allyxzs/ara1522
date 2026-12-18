# ARA 1522 — Guía de Reglas del Condominio

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1522 logo" width="124">

> Every window has a rule — know the warning, the fine and the appeal path.

Local, privado y trilingüe (EN/PT/ES). El servidor escucha solo en `127.0.0.1:15220`, usa solo la biblioteca estándar y no envía nada fuera.

## Qué hace

Una guía con forma de fachada para las reglas del condominio: cruza incidentes con la regla, ve avisos antes de la multa, estima la exposición y planifica una apelación. Privado y sin conexión.

- Condominium rules and fines explainer.
- Score, indicators, item-by-item status, warnings and next steps — computed locally from your JSON.
- Interface: building facade grid (dark premium dashboard, accent `#fbbf24`), complete in EN/PT/ES.

## Demostración (determinista, sin conexión)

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

## Captura de pantalla

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Cómo ejecutar

```sh
./bin/ara1522 demo
./bin/ara1522 explain exemplo/regras.json
./bin/ara1522 grafico assets/grafico.svg   # TypeScript: grafico imprime en stdout
./bin/ara1522 serve   # http://127.0.0.1:15220
make check
```

La interfaz web es completa en inglés, portugués y español: selector EN/PT/ES visible, preferencia guardada en `localStorage`, inglés por defecto. La CLI acepta `--lang en|pt|es`.

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1522","porta":15220}`
- `GET /api/demo` → resultado determinista de la demo en JSON
- `POST /api/explain` → analiza tu JSON (mismo formato que `exemplo/regras.json`)

## Pruebas

```sh
make check   # pruebas + diff del gráfico determinista + demo + ejemplo
```

Las pruebas cubren el núcleo, los tres diccionarios i18n (mismo conjunto de claves), selector/localStorage/inglés por defecto, los tres README enlazándose y la API HTTP.

## Privacidad

Todo se ejecuta en tu máquina. Sin cuentas, sin telemetría, sin CDN, sin llamadas de red externas. Tus datos nunca salen de `127.0.0.1`.

## Límites honestos

Límites honestos: explicador a partir de las reglas y valores que introduces, no es asesoramiento jurídico. Las multas, avisos y plazos de apelación reales vienen de los estatutos, el reglamento interno y la ley aplicable — lee esos documentos y consulta a un profesional cualificado antes de pagar o impugnar una multa.

## Licencia

MIT — ver [LICENSE](LICENSE). Parte de la familia ARA (15xx Justicia, Derechos y Sociedad).
