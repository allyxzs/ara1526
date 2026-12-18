# ARA 1526 · Calendário de Guarda Compartilhada

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Duas casas, um calendário calmo que todos conseguem ler.

## O que faz

Monta um calendário de guarda compartilhada a partir de um padrão repetido (semanas alternadas, 2-2-3, fins de semana), conta noites por casa, transições e sequências mais longas, e posiciona feriados.

Requer apenas o runtime Python; zero dependências, só biblioteca padrão. O servidor escuta em 127.0.0.1:15260 e não faz requisições externas.

![Interface](assets/print.png)

## Demo (determinística, dados fictícios)

```bash
./bin/ara1526 demo
./bin/ara1526 calendar exemplo/guarda.json
```

![Gráfico gerado pelo próprio código](assets/grafico.svg)

## Como rodar

```bash
make check
./bin/ara1526 serve   # http://127.0.0.1:15260
```

The web interface is complete in English, Portuguese and Spanish, with a visible EN/PT/ES selector, saved preference (localStorage) and English by default.

## API local

- `GET /api/health` → `{"ok":true,"agente":"ara1526","porta":15260}`
- `GET /api/demo`
- `POST /api/calendar` with the JSON shape of `exemplo/guarda.json`

## Testes

```bash
make check
```

Tests cover the core calculation, the three languages (same i18n key set in EN/PT/ES, selector, saved preference) and that the three READMEs exist and link each other. `make check` also diffs `assets/grafico.svg` against a fresh `grafico` run.

## Privacidade

Local and private by design: binds only to `127.0.0.1:15260`, no account, no cloud, no telemetry, no CDN. Your family and legal planning data never leaves your machine.

## Limites honestos

Isto é apenas um auxílio de planejamento, não é aconselhamento jurídico. Um calendário gerado aqui não cria, altera nem interpreta decisão ou acordo de guarda; siga a decisão judicial ou o acordo escrito e consulte advogado qualificado ou mediador para mudanças.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
