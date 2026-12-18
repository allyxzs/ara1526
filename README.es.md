# ARA 1526 · Calendario de Custodia Compartida

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Dos hogares, un calendario tranquilo que todos pueden leer.

## Qué hace

Crea un calendario de custodia compartida desde un patrón repetido (semanas alternadas, 2-2-3, fines de semana), cuenta noches por hogar, transiciones y rachas más largas, y ubica feriados.

Requiere solo el runtime Python; cero dependencias, solo biblioteca estándar. El servidor escucha en 127.0.0.1:15260 y no hace peticiones externas.

![Interfaz](assets/print.png)

## Demo (determinista, datos ficticios)

```bash
./bin/ara1526 demo
./bin/ara1526 calendar exemplo/guarda.json
```

![Gráfico generado por el propio código](assets/grafico.svg)

## Cómo ejecutarlo

```bash
make check
./bin/ara1526 serve   # http://127.0.0.1:15260
```

The web interface is complete in English, Portuguese and Spanish, with a visible EN/PT/ES selector, saved preference (localStorage) and English by default.

## API local

- `GET /api/health` → `{"ok":true,"agente":"ara1526","porta":15260}`
- `GET /api/demo`
- `POST /api/calendar` with the JSON shape of `exemplo/guarda.json`

## Pruebas

```bash
make check
```

Tests cover the core calculation, the three languages (same i18n key set in EN/PT/ES, selector, saved preference) and that the three READMEs exist and link each other. `make check` also diffs `assets/grafico.svg` against a fresh `grafico` run.

## Privacidad

Local and private by design: binds only to `127.0.0.1:15260`, no account, no cloud, no telemetry, no CDN. Your family and legal planning data never leaves your machine.

## Límites honestos

Esto es solo una ayuda de planificación, no es asesoramiento legal. Un calendario generado aquí no crea, cambia ni interpreta ninguna orden o acuerdo de custodia; sigue la orden judicial o el acuerdo escrito y consulta a un abogado calificado o mediador para cambios.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
