# Projekt 2 — Kustomize/Helm, środowiska dev/prod, lokalny pipeline z Trivy

Punkt startowy: kopia `project-1/` (tag `project-1-v1`).
`project-1/` jest zamrożony — zmiany robimy tylko tutaj.

## Cel
- Te same manifesty dla dev i prod bez kopiowania plików (Kustomize: base + overlays).
- Zmiana konfiguracji automatycznie uruchamia rollout (bez ręcznego `rollout restart`).
- Obraz budowany dla arm64 i amd64.
- Lokalny pipeline: build → skan Trivy → deploy.

## Struktura
- `k8s/base/` — wspólne manifesty + `kustomization.yaml` (bez Namespace i bez Secretu);
  ConfigMapa generowana przez `configMapGenerator` (nazwa z hashem zawartości)
- `k8s/overlays/dev/` — namespace `visit-counter-dev`, 1 replika, host `visit-counter-dev.k8s.orb.local`,
  własny greeting, Secret z `redis.env` (`secretGenerator`)
- `k8s/overlays/prod/` — namespace `visit-counter-prod`, 2 repliki, host `visit-counter-prod.k8s.orb.local`,
  własny greeting, Secret z `redis.env` (`secretGenerator`)

## Przygotowanie (świeży klon)
Każdy overlay potrzebuje lokalnego pliku z hasłem (nie ma go w repo):
    cp k8s/overlays/dev/redis.env.example k8s/overlays/dev/redis.env
    cp k8s/overlays/prod/redis.env.example k8s/overlays/prod/redis.env
i wpisz różne hasła (np. `openssl rand -hex 16`). Format: `REDIS_PASSWORD=wartosc`, bez cudzysłowów.

## Kroki (gałęzie p2/NN-nazwa, plan może się zmienić)
- [x] p2/00-start — kopia project-1
- [x] p2/01-kustomize-base — base z obecnych manifestów, weryfikacja `kubectl diff -k`
- [x] p2/02-overlays — dev i prod (namespace, repliki, host, osobne hasła)
- [x] p2/03-configmap-generator — ConfigMapa z hashem → zmiana konfiguracji = automatyczny rollout
- [x] p2/04-secret-generator — Secret z hashem → rotacja hasła = automatyczny rollout Redisa i aplikacji
- [x] p2/05-server-side-apply — wdrażanie przez SSA (bez kopii pliku w adnotacji), rotacja ujawnionych haseł
- [ ] dalsze kroki — dopisywane na bieżąco

## Wdrażanie (ZAWSZE z --server-side)
    kubectl config current-context
    kubectl diff  -k k8s/overlays/dev --server-side
    kubectl apply -k k8s/overlays/dev --server-side
    kubectl rollout status deployment/redis         -n visit-counter-dev --timeout=120s
    kubectl rollout status deployment/visit-counter -n visit-counter-dev --timeout=120s

## Przydatne komendy
- `kubectl kustomize k8s/overlays/dev` — podgląd wyniku, bez kontaktu z klastrem
- `kubectl get deploy -A -o custom-columns-file=../tools/deploy.cols` — CHCE vs GOTOWE
- `kubectl get endpointslices -n <ns> -o custom-columns-file=../tools/endpoints.cols` — adresy + gotowość
- `kubectl get deploy <nazwa> -n <ns> -o yaml --show-managed-fields | grep -E 'manager:|operation:'` — kto zarządza polami

## Uwagi
- Base NIE jest do wdrażania — pliki mają w środku `namespace: visit-counter` (Projekt 1).
- `apply` nie usuwa starych ConfigMap/Secretów z hashem — sprzątamy ręcznie (później: Argo CD prune).
  Przed usunięciem sprawdź, czy żaden Deployment się do nich nie odwołuje.
- Nie mieszaj `apply` bez `--server-side` z SSA — wróciłyby adnotacje z kopią pliku.
- Konflikt SSA = ktoś zmienił pole ręcznie. Najpierw ustal kto i dlaczego; `--force-conflicts` tylko świadomie.
- Sekrety: w repo tylko pliki `*.example`. Prawdziwe `*-secret.yaml` i `*.env` są w `.gitignore` (katalog główny repo).