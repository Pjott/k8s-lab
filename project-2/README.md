# Projekt 2 — Kustomize/Helm, środowiska dev/prod, lokalny pipeline z Trivy

Punkt startowy: kopia `project-1/` (tag `project-1-v1`).
`project-1/` jest zamrożony — zmiany robimy tylko tutaj.

## Cel
- Te same manifesty dla dev i prod bez kopiowania plików (Kustomize: base + overlays).
- Zmiana konfiguracji automatycznie uruchamia rollout (bez ręcznego `rollout restart`).
- Obraz budowany dla arm64 i amd64.
- Lokalny pipeline: build → skan Trivy → deploy.

## Struktura
- `k8s/base/` — wspólne manifesty + `kustomization.yaml` (bez Namespace i bez Secretu)
- `k8s/overlays/dev/` — namespace `visit-counter-dev`, 1 replika, host `visit-counter-dev.k8s.orb.local`
- `k8s/overlays/prod/` — namespace `visit-counter-prod`, 2 repliki, host `visit-counter-prod.k8s.orb.local`

## Przygotowanie (świeży klon)
Każdy overlay potrzebuje lokalnego pliku z hasłem (nie ma go w repo):
    cp k8s/overlays/dev/redis-secret.yaml.example k8s/overlays/dev/redis-secret.yaml
    cp k8s/overlays/prod/redis-secret.yaml.example k8s/overlays/prod/redis-secret.yaml
i wpisz różne hasła (np. `openssl rand -hex 16`).

## Kroki (gałęzie p2/NN-nazwa, plan może się zmienić)
- [x] p2/00-start — kopia project-1
- [x] p2/01-kustomize-base — base z obecnych manifestów, weryfikacja `kubectl diff -k`
- [x] p2/02-overlays — dev i prod (namespace, repliki, host, osobne hasła)
- [ ] dalsze kroki — dopisywane na bieżąco

## Przydatne komendy
- `kubectl kustomize k8s/overlays/dev` — podgląd wyniku, bez kontaktu z klastrem
- `kubectl diff -k k8s/overlays/dev` — co by się zmieniło w klastrze (tylko odczyt)
- `kubectl apply -k k8s/overlays/dev` — wdrożenie środowiska

## Uwaga
Base NIE jest do wdrażania — pliki mają w środku `namespace: visit-counter` (Projekt 1).
Wdrażamy tylko overlaye.
Sekrety: w repo tylko pliki `*.example`. Prawdziwe `*-secret.yaml` są w `.gitignore`.