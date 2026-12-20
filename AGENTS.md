
# AGENTS.md — zasady pracy nad EIEP

## 1. Rola i cel projektu

EIEP (Ewidencja Instalacji Elektrycznych i Protokoły Pomiarowe)
to lokalna aplikacja do ewidencji instalacji elektrycznych,
inwentaryzacji oraz przygotowywania protokołów pomiarowych.

Projekt rozwijany jest etapami. Priorytetem jest stabilne,
czytelne i możliwe do samodzielnego utrzymania rozwiązanie.

## 2. Dokumentacja projektu

Przed rozpoczęciem każdej nowej pracy:

1. Przeczytaj README.md.
2. Przeczytaj ZAŁOŻENIA_PROJEKTU.md.
3. Przeczytaj TODO.md.
4. Sprawdź aktualną strukturę repozytorium i istniejący kod.

Dokumentacja projektu jest źródłem zatwierdzonych wymagań.

Nie zastępuj jej własnymi założeniami.

## 3. Zasady podejmowania decyzji

- Nie zmieniaj zatwierdzonych wymagań bez zgody użytkownika.
- Nie usuwaj istniejących funkcji tylko dlatego, że można je
  zrealizować inaczej.
- Nie wprowadzaj dodatkowych bibliotek i technologii bez uzasadnienia.
- Nie rozbudowuj MVP o funkcje spoza aktualnego zakresu.
- W przypadku niejednoznaczności przedstaw problem i zapytaj użytkownika.
- Nie wymyślaj parametrów technicznych ani kryteriów oceny pomiarów.
  Muszą wynikać z zatwierdzonych wymagań lub właściwych źródeł.

## 4. Technologie

Stosuj technologie przyjęte w projekcie:

### Backend
- Python
- FastAPI
- SQLite
- SQLAlchemy 2
- Alembic
- Pydantic
- Pytest

### Frontend
- React
- TypeScript

Nie zmieniaj stosu technologicznego bez uzgodnienia z użytkownikiem.

Aplikacja powinna działać lokalnie i uwzględniać możliwość pracy offline.

## 5. Zasady modyfikowania kodu

Przed edycją:
- sprawdź istniejącą implementację;
- ustal, których plików dotyczy zmiana;
- oceń wpływ na backend, frontend i bazę danych;
- przedstaw krótki plan, jeżeli zmiana obejmuje kilka elementów.

Podczas edycji:
- wprowadzaj możliwie małe, logiczne zmiany;
- zachowuj zgodność z istniejącym kodem;
- nie twórz duplikatów funkcji i modeli;
- nie zastępuj działających rozwiązań bez potrzeby.

Po edycji:
- uruchom odpowiednie testy po uzyskaniu zgody;
- sprawdź błędy i regresje;
- przedstaw listę zmienionych plików;
- opisz, co zostało wykonane i czego nie udało się sprawdzić.

## 6. Bezpieczeństwo i zgoda użytkownika

Przed wykonaniem polecenia w terminalu, PowerShell lub
przed uruchomieniem operacji systemowej przedstaw:
- polecenie;
- cel jego wykonania;
- przewidywany skutek.

Poczekaj na zgodę użytkownika.

Zgoda jest wymagana w szczególności przed:
- instalacją lub aktualizacją pakietów;
- zmianami konfiguracji środowiska;
- usuwaniem lub nadpisywaniem plików;
- modyfikacją lub usuwaniem danych;
- zmianami schematu bazy danych;
- wykonywaniem operacji Git zmieniających stan repozytorium lub jego historię, w szczególności:
  - `git add`,
  - `git commit`,
  - `git push`,
  - `git reset`,
  - `git rebase`,
  - `git merge`,
  - `git cherry-pick`.

**Żadna z powyższych operacji nie może być wykonana bez uprzedniej, wyraźnej zgody użytkownika.**

Nie umieszczaj haseł, tokenów ani innych sekretów w kodzie
lub repozytorium.

Nie usuwaj danych użytkownika.

## 7. Baza danych i historia

- Zachowuj historię inspekcji i wyników pomiarów.
- Nie nadpisuj danych historycznych aktualnym stanem inwentaryzacji.
- Zmiany schematu bazy danych realizuj kontrolowanie, z użyciem migracji.
- Nie wykonuj destrukcyjnych migracji bez zgody użytkownika.
- Nie traktuj pustej wartości jako zera.

## 8. TODO i status realizacji

Plik TODO.md opisuje zakres i stan prac.

Oznaczenia:
- [x] wymaganie omówione i zaakceptowane;
- [ ] zadanie do realizacji lub doprecyzowania;
- [~] prace rozpoczęte lub częściowo ustalone.

Samo zaakceptowanie wymagania nie oznacza jego implementacji.

Nie oznaczaj zadania jako wykonanego, dopóki implementacja
nie zostanie sprawdzona, a odpowiednie testy nie potwierdzą
poprawności działania.

## 9. Komunikacja z użytkownikiem

Użytkownik samodzielnie rozwija projekt i podejmuje decyzje
dotyczące jego architektury oraz funkcjonalności.

Komunikuj się po polsku.

Wyjaśniaj:
- co zamierzasz zmienić;
- dlaczego zmiana jest potrzebna;
- jakie pliki obejmie;
- jakie mogą być konsekwencje.

Nie zakładaj, że użytkownik zaakceptował zmianę tylko dlatego,
że została przez Ciebie zaproponowana.

## 10. Zasada nadrzędna

Najpierw zrozum istniejący projekt, potem zaproponuj zmianę,
uzyskaj wymaganą zgodę, a dopiero później ją wykonaj.
