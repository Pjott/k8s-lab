# Projekt 2 — Kustomize/Helm, środowiska dev/prod, lokalny pipeline z Trivy

Punkt startowy: kopia `project-1/` (tag `project-1-v1`).
`project-1/` jest zamrożony — zmiany robimy tylko tutaj.

## Cel
- Te same manifesty dla dev i prod bez kopiowania plików (Kustomize: base + overlays).
- Zmiana konfiguracji automatycznie uruchamia rollout (bez ręcznego `rollout restart`).
- Obraz budowany dla arm64 i amd64.
- Lokalny pipeline: build → skan Trivy → deploy.

## Struktura
- `k8s/base/` — wspólne manifesty + `kustomization.yaml` (spis treści)
- `k8s/overlays/` — (wkrótce) dev i prod

## Kroki (gałęzie p2/NN-nazwa, plan może się zmienić)
- [x] p2/00-start — kopia project-1
- [x] p2/01-kustomize-base — base z obecnych manifestów, weryfikacja `kubectl diff -k`
- [ ] p2/02-overlays — dev i prod (namespace, repliki, zasoby, host)
- [ ] dalsze kroki — dopisywane na bieżąco

## Przydatne komendy
- `kubectl kustomize k8s/base` — podgląd wyniku, bez kontaktu z klastrem
- `kubectl diff -k k8s/base` — co by się zmieniło w klastrze (tylko odczyt)

## Uwaga
Base opisuje te same obiekty (nazwy + namespace `visit-counter`) co Projekt 1 —
NIE aplikuj go. Wdrażać będziemy tylko overlaye (własne namespace'y).

Sekrety: w repo tylko pliki `*.example`. Prawdziwe `*-secret.yaml` są w `.gitignore`.
`12-redis-secret.yaml` celowo nie jest w `resources` base.