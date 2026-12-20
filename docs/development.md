# Uruchamianie środowiska developerskiego EIEP

## Wymagania

- Python 3.11 lub nowszy.
- Node.js 20.19+ albo 22.12+ oraz npm.
- Zależności backendu i frontendu zainstalowane lokalnie.

Pierwsze pobranie zależności wymaga dostępu do skonfigurowanych rejestrów pakietów lub lokalnego cache. Po instalacji aplikacja nie wymaga Internetu.

## Konfiguracja

Skonfiguruj `.env` na podstawie `.env.example`. Tryb pracy, host i port backendu oraz ścieżki obu baz są wymagane; brak któregoś z tych ustawień powoduje czytelny błąd. Backend wczytuje je przez Pydantic Settings. Vite odczytuje z tego samego pliku host i port, z których buduje adres proxy API.

- `EIEP_ENVIRONMENT` — wymagany tryb: `development`, `test` lub `production`.
- `EIEP_BACKEND_HOST` i `EIEP_BACKEND_PORT` — wymagany adres nasłuchu backendu; te same wartości określają cel proxy Vite.
- `EIEP_APP_DATABASE_PATH` — wymagana ścieżka bazy aplikacji, w przykładzie `data/eiep.db`.
- `EIEP_TEST_DATABASE_PATH` — wymagana ścieżka bazy testowej, w przykładzie `test_data/eiep_test.db`; musi leżeć w katalogu `test_data` i być różna od bazy aplikacji.
- `EIEP_SQLITE_BUSY_TIMEOUT_SECONDS` — limit oczekiwania SQLite na blokadę.

Ścieżki względne są interpretowane względem katalogu głównego repozytorium. `.env` i pliki baz danych są wykluczone z Git.

## Backend

W PowerShell, z katalogu `backend`:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
alembic upgrade head
python -m app.run
```

API i dokumentacja OpenAPI są dostępne lokalnie pod `/api/health` i `/docs`.

## Frontend

W drugim terminalu, z katalogu `frontend`:

```powershell
npm install
npm run dev
```

Vite działa pod `http://127.0.0.1:5173` i przekazuje żądania `/api` do backendu. Host i port backendu pochodzą z tych samych ustawień `.env`, których używa launcher `python -m app.run`.

## Zbudowana aplikacja

Z katalogu `frontend` uruchom `npm run build`. Następnie uruchom backend. Jeśli istnieje `frontend/dist`, FastAPI udostępni z niego frontend oraz API z tego samego źródła.

## Testy

Z katalogu `backend` uruchom:

```powershell
python -m pytest
```

Testy pobierają ścieżki przez centralne ustawienia i wymuszają tryb `test`, w którym aktywną bazą jest skonfigurowana baza testowa. Testy wykonują migracje wyłącznie na tej fizycznej bazie SQLite, a po teście usuwają ją razem z plikami WAL/SHM/journal. Sprzątanie sprawdza rozwiązane ścieżki wszystkich plików i odmawia usunięcia, gdy baza lub sidecar wskazuje poza `test_data` albo koliduje z bazą aplikacji. Testy nie używają `:memory:`.

## Migracje

Nowa rewizja powinna być generowana i przeglądana w katalogu `backend`. Początkowa rewizja jest pusta — nie wprowadza tabel funkcjonalnych. Nie uruchamiaj migracji cofających na bazie z danymi bez osobnej kopii i przeglądu.
