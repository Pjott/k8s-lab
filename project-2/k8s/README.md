# Projekt 2 — Kustomize/Helm, środowiska dev/prod, lokalny pipeline z Trivy

Punkt startowy: kopia `project-1/` (tag `project-1-v1`).
`project-1/` jest zamrożony — zmiany robimy tylko tutaj.

## Cel
- Te same manifesty dla dev i prod bez kopiowania plików (Kustomize: base + overlays).
- Zmiana konfiguracji automatycznie uruchamia rollout (bez ręcznego `rollout restart`).
- Obraz budowany dla arm64 i amd64.
- Lokalny pipeline: build → skan Trivy → deploy.

## Kroki (gałęzie p2/NN-nazwa, plan może się zmienić)
- [x] p2/00-start — kopia project-1
- [ ] p2/01-kustomize-base — base z obecnych manifestów
- [ ] p2/02-overlays — dev i prod (namespace, repliki, zasoby, host)
- [ ] dalsze kroki — dopisywane na bieżąco

## Uwaga
Dopóki nie ma overlayów, NIE aplikuj `project-2/k8s/` — opisuje te same
obiekty (nazwy + namespace `visit-counter`) co Projekt 1.

Sekrety: w repo tylko pliki `*.example`. Prawdziwe `*-secret.yaml` są w `.gitignore`.