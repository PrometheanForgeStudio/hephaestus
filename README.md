# Hephaestus

AI workflow engine: nodes, runs, model providers and downloads.

**Status:** the engine and its web API, moved from
[Apollo](https://github.com/PrometheanForgeStudio/apollo) (its history stays there). The flow
editor has not moved yet.

## A plugin

This repository is a plugin of an app made from
[prometheus-shadcn](https://github.com/PrometheanForgeStudio/prometheus-shadcn), loaded as the app
starts:

| Folder | What it is |
| --- | --- |
| `hephaestus/` | the engine; standard library only |
| `hephaestus_server/` | its web API, which the app configures with `host.configure` |

An app ships it by listing it in `app.json` (`prometheus pin-plugin <address> <tag>` prints the
entry). While working on it: `prometheus serve --plugin <this folder>`.

## Checks

```bash
python3 -m unittest discover -s tests -t .       # the engine alone
python3 scripts/check_plugin.py <app server>     # it loads as a plugin
```

## What belongs here

AI workflows that are useful beyond creative work, but not in every app.

## Depends on

prometheus-shadcn, only in its server and web adapters.

## Licence

Apache-2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
