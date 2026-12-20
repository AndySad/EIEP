# Architektura szkieletu EIEP

## Zakres

EIEP jest lokalnym modularnym monolitem. Backend FastAPI i frontend React/TypeScript są uruchamiane osobno podczas developmentu. Po zbudowaniu frontendu backend może udostępniać pliki z `frontend/dist`. Szkielet nie zawiera funkcji domenowych EIEP.

## Backend

- `backend/app/core/` zawiera centralne ustawienia Pydantic Settings i wspólne błędy.
- `backend/app/db/` zawiera bazę metadanych SQLAlchemy, konfigurację SQLite i fabrykę sesji.
- `backend/app/api/` zawiera routery infrastrukturalne HTTP.
- `backend/app/modules/` jest miejscem na późniejsze moduły domenowe. Modele, schematy, usługi i routery domenowe mają być umieszczane wewnątrz swoich modułów.
- `backend/alembic/` zawiera migracje. Początkowa rewizja jest celowo pusta i nie tworzy tabel domenowych.

## SQLite

Tryb, host, port i ścieżki baz są wymagane w głównym `.env`. Ścieżki są konfigurowane przez `EIEP_APP_DATABASE_PATH` i `EIEP_TEST_DATABASE_PATH`; `.env.example` podaje przykłady `data/eiep.db` i `test_data/eiep_test.db`, bez domyślnych ścieżek w kodzie. Tryb testowy aktywuje wyłącznie skonfigurowaną ścieżkę testową. Obie bazy używają SQLAlchemy 2 oraz tego samego mechanizmu tworzenia silnika, kluczy obcych, WAL i migracji Alembic.

`EIEP_BACKEND_HOST` i `EIEP_BACKEND_PORT` są odczytywane przez launcher Uvicorna oraz konfigurację proxy Vite. Launcher uruchamia się poleceniem `python -m app.run`, bez ponownego podawania adresu.

Konfiguracja testowa waliduje, że ścieżki są rozłączne, a testowa baza leży w `test_data`. Sprzątanie sprawdza kanoniczne ścieżki bazy aplikacji, testu i plików WAL/SHM/journal przed usunięciem. Jeśli dowiązanie sidecara prowadzi poza `test_data`, sprzątanie odmawia działania.

Sesje SQLAlchemy zarządzają transakcjami. Zależność HTTP zatwierdza zakończoną bez błędu transakcję, wycofuje ją przy wyjątku i zawsze zamyka sesję.

## Frontend i API

Podczas developmentu Vite działa na `127.0.0.1:5173`. Backend nasłuchuje na hoście i porcie z `.env`; launcher i proxy Vite odczytują te same wartości. Żądania `/api` są przekazywane przez proxy Vite, więc frontend może używać ścieżek względnych i nie wymaga konfiguracji CORS dla tego przepływu. Backend udostępnia `/api/health` jako kontrakt diagnostyczny.

Po `npm run build` katalog `frontend/dist` jest serwowany przez FastAPI z tego samego pochodzenia co API.

## Dane lokalne i offline

Baza danych oraz pliki użytkownika pozostają lokalne. Zależności są pobierane podczas przygotowania środowiska, a nie przy uruchamianiu aplikacji. Po zainstalowaniu zależności frontend i backend mogą działać bez Internetu.
