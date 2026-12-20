# TODO — EIEP
**Ewidencja Instalacji Elektrycznych i Protokoły Pomiarowe**

Stan dokumentu: **2026-12-20**

## Oznaczenia

- `[x]` — wymaganie omówione i zaakceptowane; data oznacza datę ustalenia.
- `[ ]` — do wykonania lub doprecyzowania.
- `[~]` — rozpoczęte albo częściowo ustalone; wymaga dokończenia.

**Uwaga:** oznaczenie `[x]` nie potwierdza implementacji w kodzie. Potwierdzenie wykonania programistycznego wymaga sprawdzenia repozytorium i testów.

---

# ETAP 0 — Założenia i architektura

- [x] Ustalono nazwę aplikacji: EIEP — Ewidencja Instalacji Elektrycznych i Protokoły Pomiarowe.  
  Data: 2026-12-18
- [x] Ustalono lokalny charakter aplikacji i preferencję działania offline.  
  Data: 2026-12-18
- [x] Ustalono technologie: Python, FastAPI, React, TypeScript, SQLite, SQLAlchemy 2, Alembic, Pydantic, Pytest.  
  Data: 2026-12-18
- [x] Ustalono architekturę modularnego monolitu i jedną bazę SQLite.  
  Data: 2026-12-18
- [x] Ustalono przechowywanie plików poza bazą danych.  
  Data: 2026-12-18
- [x] Ustalono potrzebę historii zmian, wersjonowania i zachowania danych historycznych.  
  Data: 2026-12-18
- [x] Ustalono polski interfejs i format daty RRRR-MM-DD.  
  Data: 2026-12-18
- [ ] Przygotować kompletną strukturę katalogów backendu i frontendu.
- [ ] Przygotować konfigurację środowiska i pliki `.env`.
- [ ] Przygotować konfigurację logowania, obsługi błędów i walidacji.
- [ ] Przygotować mechanizm inicjalizacji bazy i migracji Alembic.
- [ ] Przygotować testy podstawowej konfiguracji i połączenia z bazą.
- [ ] Przygotować instrukcję instalacji i uruchomienia lokalnego.

# ETAP 1 — Baza danych, pliki i bezpieczeństwo danych

- [x] Ustalono SQLite jako bazę danych MVP.  
  Data: 2026-12-18
- [x] Ustalono włączenie kluczy obcych i trybu WAL.  
  Data: 2026-12-18
- [x] Ustalono przechowywanie zdjęć, planów i dokumentów poza bazą.  
  Data: 2026-12-18
- [x] Ustalono zachowanie historii zamiast fizycznego usuwania danych.  
  Data: 2026-12-18
- [x] Ustalono wersjonowanie generowanych dokumentów.  
  Data: 2026-12-18
- [ ] Opracować kompletny model tabel i relacji.
- [ ] Zdefiniować zasady identyfikatorów wewnętrznych i numeracji widocznej.
- [ ] Zdefiniować mechanizm archiwizacji danych i plików.
- [ ] Zaimplementować kopie zapasowe bazy oraz katalogu plików.
- [ ] Przygotować procedurę odtwarzania kopii zapasowej.
- [ ] Zdefiniować zasady spójności danych i obsługi osieroconych plików.
- [ ] Przygotować testy migracji, archiwizacji i odtwarzania.

# ETAP 2 — Ewidencja obiektów i infrastruktury

- [x] Ustalono strukturę: obiekty → budynki → kondygnacje → pomieszczenia.  
  Data: 2026-12-18
- [x] Ustalono obsługę infrastruktury zewnętrznej i punktów poza budynkami.  
  Data: 2026-12-18
- [x] Ustalono możliwość ewidencji parkingów, dróg, ścieżek, ogrodzeń, przyłączy i instalacji zewnętrznych.  
  Data: 2026-12-18
- [x] Ustalono możliwość wyłączenia monitorowania obiektu bez usuwania jego historii i dokumentów.  
  Data: 2026-12-20
- [x] Ustalono oddzielne prezentowanie terminów kontroli, oceny technicznej i otwartych zaleceń.  
  Data: 2026-12-20
- [ ] Opracować model danych obiektu, budynku, kondygnacji i pomieszczenia.
- [ ] Zaimplementować rejestr obiektów.
- [ ] Zaimplementować rejestr budynków, kondygnacji i pomieszczeń.
- [ ] Zaimplementować ewidencję infrastruktury zewnętrznej.
- [ ] Zaimplementować status monitorowania obiektu.
- [ ] Zaimplementować historię zmian struktury obiektu.

# ETAP 3 — Moduł planów 2D i inwentaryzacji

- [x] Ustalono, że moduł 2D jest narzędziem szkicowym, a nie pełnym CAD.  
  Data: 2026-11-17
- [x] Ustalono, że nie ma potrzeby odwzorowywania grubości i rodzaju ścian.  
  Data: 2026-11-17
- [x] Ustalono siatkę pomocniczą o kroku 1 m.  
  Data: 2026-11-17
- [x] Ustalono możliwość przesuwania pomieszczeń i łączenia ich wspólnymi ścianami.  
  Data: 2026-11-17
- [x] Ustalono brak potrzeby modelowania mebli i przeszkód na obecnym etapie.  
  Data: 2026-11-17
- [x] Ustalono obsługę podkładu rastrowego/PDF z możliwością włączania i wyłączania widoczności.  
  Data: 2026-11-17
- [x] Ustalono, że rozwiązanie ma działać bez AI i bez konieczności posiadania telefonu z LiDAR.  
  Data: 2026-11-17
- [x] Ustalono oddzielenie modułu 2D od głównego wątku projektowego.  
  Data: 2026-12-18
- [x] Ustalono oddzielenie identyfikatora wewnętrznego punktu od jego widocznego oznaczenia; oznaczenie może się zmieniać, a historia pozostaje zachowana.  
  Data: 2026-12-20
- [~] Doprecyzować ostateczny zakres importu formatów DXF, DWG, PDF, PNG i JPG.
- [ ] Opracować model danych planów i podkładów.
- [ ] Przygotować edytor szkiców 2D.
- [ ] Dodać tworzenie i edycję pomieszczeń.
- [ ] Dodać przesuwanie pomieszczeń i łączenie wspólnych ścian.
- [ ] Dodać rozmieszczanie punktów elektrycznych.
- [ ] Dodać oznaczanie obwodów i tras kablowych.
- [ ] Dodać obsługę infrastruktury zewnętrznej.
- [ ] Dodać historię planów i archiwalny stan instalacji.

# ETAP 4 — Model instalacji elektrycznej

- [x] Ustalono ewidencję rozdzielnic, obwodów, aparatów i punktów elektrycznych.  
  Data: 2026-12-18
- [x] Ustalono, że jedno pomieszczenie może zawierać punkty należące do różnych obwodów.  
  Data: 2026-10-23
- [x] Ustalono, że jeden punkt należy do jednego obwodu.  
  Data: 2026-12-18
- [x] Ustalono możliwość powiązania tras kablowych z obwodami i rozdzielnicami.  
  Data: 2026-12-18
- [x] Ustalono, że nieznane dane techniczne mogą pozostać puste i nie blokują zapisu.  
  Data: 2026-12-20
- [x] Ustalono szablony obwodów i punktów elektrycznych.  
  Data: 2026-12-20
- [x] Ustalono numerację punktów resetowaną w każdym pomieszczeniu.  
  Data: 2026-12-18
- [x] Ustalono kolejność numerowania gniazd: pierwsze najbliżej drzwi po lewej stronie, dalej zgodnie z ruchem wskazówek zegara.  
  Data: 2026-12-18
- [ ] Opracować szczegółowy model rozdzielnic.
- [ ] Opracować szczegółowy model obwodów.
- [ ] Opracować szczegółowy model punktów elektrycznych.
- [ ] Opracować model tras kablowych i powiązań.
- [ ] Zaimplementować rejestr rozdzielnic.
- [ ] Zaimplementować rejestr obwodów.
- [ ] Zaimplementować rejestr punktów.
- [ ] Zaimplementować powiązania punktów z obwodami.
- [ ] Zaimplementować historię zmian i wymiany punktów.
- [ ] Zaimplementować szablony obwodów i punktów.

# ETAP 5 — Rozdzielnice i aparatura

- [x] Ustalono ewidencję aparatów jako osobnych rekordów.  
  Data: 2026-12-18
- [x] Ustalono kategorie aparatów: wyłącznik główny, rozłącznik, wyłącznik nadprądowy, RCD, RCBO, SPD, stycznik, bezpiecznik i inne.  
  Data: 2026-12-18
- [x] Ustalono bibliotekę typów aparatów z możliwością nadpisania danych w konkretnej instancji.  
  Data: 2026-12-20
- [x] Ustalono, że zmiana wpisu w bibliotece nie może zmieniać już istniejących aparatów.  
  Data: 2026-12-20
- [x] Ustalono możliwość wielu źródeł zasilania rozdzielnicy.  
  Data: 2026-12-20
- [x] Ustalono, że źródła zasilania w MVP będą opisane prosto, bez rozbudowanego katalogu urządzeń źródłowych.  
  Data: 2026-12-20
- [x] Ustalono możliwość zasilania jednej rozdzielnicy z innej rozdzielnicy.  
  Data: 2026-12-20
- [x] Ustalono przechowywanie zdjęć całych rozdzielnic jako stanu AS-IS, bez zdjęć poszczególnych aparatów.  
  Data: 2026-12-18
- [ ] Doprecyzować pola wspólne aparatów.
- [ ] Doprecyzować pola specjalistyczne dla poszczególnych kategorii.
- [ ] Opracować model połączeń aparatów i obwodów.
- [ ] Zaimplementować bibliotekę aparatów.
- [ ] Zaimplementować edycję instancji aparatu.
- [ ] Zaimplementować rejestr źródeł zasilania rozdzielnic.
- [ ] Zaimplementować powiązania rozdzielnic nadrzędnych i podrzędnych.

# ETAP 6 — Elektrycy i mierniki

- [x] Ustalono rejestr elektryków i ich kwalifikacji.  
  Data: 2026-12-18
- [x] Ustalono możliwość wielu kwalifikacji jednej osoby i zapisywania zakresów oraz terminów ważności.  
  Data: 2026-12-18
- [x] Ustalono dezaktywację zamiast usuwania osoby z rejestru.  
  Data: 2026-12-18
- [x] Ustalono elastyczny skład zespołu kontrolującego: jedna lub więcej osób, bez wymuszonych ról.  
  Data: 2026-12-20
- [x] Ustalono możliwość wpisania kontrolującego bezpośrednio do kontroli, nawet jeśli nie ma go w rejestrze.  
  Data: 2026-12-20
- [x] Ustalono, że kontrolujący nie musi mieć konta w EIEP.  
  Data: 2026-12-20
- [x] Ustalono zapisywanie danych kontrolujących w migawce dokumentu podczas generowania protokołu.  
  Data: 2026-12-20
- [x] Ustalono rejestr mierników wraz z funkcjami, zakresami, numerami identyfikacyjnymi i historią metrologiczną.  
  Data: 2026-12-18
- [ ] Opracować model elektryka i kwalifikacji.
- [ ] Opracować model miernika i historii wzorcowania/sprawdzeń.
- [ ] Zaimplementować rejestr elektryków.
- [ ] Zaimplementować rejestr kwalifikacji.
- [ ] Zaimplementować rejestr mierników.
- [ ] Powiązać wyniki pomiarów z miernikiem.
- [ ] Przygotować migawki kwalifikacji na potrzeby dokumentów.

# ETAP 7 — Pomiary

- [x] Ustalono pomiary rezystancji izolacji.  
  Data: 2026-12-18
- [x] Ustalono pomiary impedancji pętli zwarcia.  
  Data: 2026-12-18
- [x] Ustalono pomiary RCD: prąd i czas zadziałania.  
  Data: 2026-12-18
- [x] Ustalono pomiary ciągłości przewodów ochronnych PE.  
  Data: 2026-12-18
- [x] Ustalono oddzielenie stałego punktu pomiarowego od wyniku pomiaru w konkretnej kontroli.  
  Data: 2026-12-20
- [x] Ustalono wielokrotne punkty pomiarowe dla RCD i pętli zwarcia oraz prezentowanie najsłabszego wyniku.  
  Data: 2026-12-18
- [x] Ustalono jeden wynik próby przyciskiem TEST dla danego urządzenia RCD.  
  Data: 2026-12-18
- [x] Ustalono kopiowanie danych opisowych poprzedniego punktu przy dodawaniu podobnego punktu, z automatycznym zwiększeniem numeru opisu i wyczyszczeniem wyników.  
  Data: 2026-10-23
- [x] Ustalono rozdzielenie pomieszczenia i obwodu jako niezależnych pól.  
  Data: 2026-10-23
- [x] Ustalono statusy wyników: zgodny, niezgodny, nieoceniony, niezmierzony.  
  Data: 2026-12-20
- [x] Ustalono trzy poziomy oceny: wynik pomiaru, element instalacji i cała kontrola.  
  Data: 2026-12-20
- [x] Ustalono, że końcowa ocena należy do osoby kontrolującej; aplikacja nie narzuca automatycznie oceny całej instalacji.  
  Data: 2026-12-20
- [ ] Opracować szczegółowe formularze dla poszczególnych rodzajów pomiarów.
- [ ] Opracować walidację danych pomiarowych.
- [ ] Zaimplementować obsługę wielu punktów pomiarowych.
- [ ] Zaimplementować powiązanie wyników z punktami, obwodami, aparatami i miernikami.
- [ ] Zaimplementować ocenę wyniku i prezentację najsłabszych rezultatów.
- [ ] Przygotować testy obliczeń i walidacji.

# ETAP 8 — PWP i oświetlenie awaryjne

- [x] Rozszerzono zakres MVP o PWP.  
  Data: 2026-12-18
- [x] Rozszerzono zakres MVP o oświetlenie awaryjne.  
  Data: 2026-12-18
- [x] Ustalono pomiary natężenia oświetlenia i czasu podtrzymania opraw.  
  Data: 2026-12-18
- [x] Ustalono mapę punktów pomiarowych oświetlenia awaryjnego.  
  Data: 2026-12-18
- [ ] Opracować formularz kontroli PWP.
- [ ] Opracować model urządzeń i elementów PWP.
- [ ] Opracować formularz pomiarów oświetlenia awaryjnego.
- [ ] Opracować model opraw i punktów pomiarowych.
- [ ] Zaimplementować pomiary natężenia oświetlenia.
- [ ] Zaimplementować pomiary czasu podtrzymania.
- [ ] Zaimplementować mapę punktów pomiarowych.
- [ ] Przygotować testy i walidację danych.

# ETAP 9 — Kontrole okresowe i zakresy

- [x] Ustalono kontrole pełne, częściowe, po naprawie/modernizacji oraz kontrole o zakresie własnym.  
  Data: 2026-12-18
- [x] Ustalono, że zakres kontroli wynika ze zlecenia.  
  Data: 2026-12-18
- [x] Ustalono, że kontrola częściowa po naprawie obejmuje elementy objęte naprawą i elementy zależne.  
  Data: 2026-12-18
- [x] Ustalono niezależne monitorowanie terminów kontroli pięcioletnich i rocznych.  
  Data: 2026-12-20
- [x] Ustalono, że kontrola częściowa nie przesuwa automatycznie terminu kontroli pełnej.  
  Data: 2026-12-20
- [x] Ustalono, że każda kontrola zachowuje własną, niezmienną migawkę zakresu.  
  Data: 2026-12-20
- [x] Ustalono możliwość korzystania z szablonów zakresów kontroli.  
  Data: 2026-12-18
- [ ] Opracować model kontroli i jej statusów.
- [ ] Opracować model zakresu kontroli i jego migawki.
- [ ] Opracować szablony zakresów.
- [ ] Zaimplementować tworzenie kontroli.
- [ ] Zaimplementować wybór obiektów, rozdzielnic, obwodów, punktów i urządzeń do zakresu.
- [ ] Zaimplementować terminy i mechanizm przypomnień.
- [ ] Zaimplementować dashboard terminów i statusów.
- [ ] Przygotować testy niezależnego liczenia terminów.

# ETAP 10 — Usterki, zalecenia i uwagi

- [x] Ustalono oddzielny dokument zaleceń i uwag.  
  Data: 2026-12-20
- [x] Ustalono rozdzielenie niezgodności, zaleceń eksploatacyjnych i uwag.  
  Data: 2026-12-20
- [x] Ustalono, że nie każda uwaga jest usterką i nie każda usterka musi mieć zalecenie.  
  Data: 2026-12-20
- [x] Ustalono rejestr zaleceń z historią statusów.  
  Data: 2026-12-20
- [x] Ustalono statusy: otwarte, w realizacji, zgłoszone jako wykonane, zweryfikowane/zamknięte.  
  Data: 2026-12-20
- [x] Ustalono oddzielenie zgłoszenia wykonania od weryfikacji przez elektryka.  
  Data: 2026-12-20
- [x] Ustalono prezentowanie otwartych zaleceń podczas kolejnej kontroli.  
  Data: 2026-12-20
- [x] Ustalono zachowanie zaleceń w dokumentacji historycznej po ich zamknięciu.  
  Data: 2026-12-20
- [ ] Opracować model niezgodności, zaleceń i uwag.
- [ ] Zaimplementować rejestr i historię statusów.
- [ ] Powiązać zalecenia z elementami instalacji i wynikami pomiarów.
- [ ] Zaimplementować weryfikację wykonania.
- [ ] Zaimplementować prezentowanie otwartych zaleceń w kolejnych kontrolach.

# ETAP 11 — Dokumentacja i obieg zatwierdzania

- [x] Ustalono DOCX jako punkt wyjścia dla szablonów dokumentów.  
  Data: 2026-12-18
- [x] Ustalono elastyczny model obiegu dokumentów.  
  Data: 2026-12-18
- [x] Ustalono możliwość wykorzystania danych z DOCX/XLSX w końcowym PDF.  
  Data: 2026-12-18
- [x] Ustalono oddzielenie generowania dokumentu od jego zatwierdzenia.  
  Data: 2026-12-20
- [x] Ustalono, że każde ponowne generowanie tworzy nową wersję dokumentu.  
  Data: 2026-12-18
- [x] Ustalono zachowywanie poprzednich wersji.  
  Data: 2026-12-18
- [x] Ustalono zamrożenie danych kontrolujących w migawce wygenerowanego dokumentu.  
  Data: 2026-12-20
- [x] Ustalono osobny dokument fotograficzny.  
  Data: 2026-12-20
- [x] Ustalono możliwość zdjęć przed i po usunięciu usterki.  
  Data: 2026-12-20
- [ ] Opracować szczegółowy model dokumentów, wersji i zatwierdzeń.
- [ ] Opracować model szablonów DOCX/XLSX.
- [ ] Opracować konfigurację etapów i przejść obiegu.
- [ ] Przygotować szablon protokołu głównego.
- [ ] Przygotować szablony protokołów pomiarowych.
- [ ] Przygotować dokument PWP.
- [ ] Przygotować dokument oświetlenia awaryjnego.
- [ ] Przygotować dokument zaleceń i uwag.
- [ ] Przygotować dokumentację fotograficzną.
- [ ] Zaimplementować generowanie DOCX/XLSX.
- [ ] Zaimplementować generowanie końcowego PDF.
- [ ] Zaimplementować zatwierdzanie i archiwizację.
- [ ] Zaimplementować historię wersji i korekt.

# ETAP 12 — Wyszukiwanie i nawigacja

- [x] Ustalono zakres wyszukiwania obejmujący obiekty, budynki, pomieszczenia, rozdzielnice, obwody, punkty, pomiary, kontrole, zalecenia, dokumenty, elektryków i mierniki.  
  Data: ustalenie wcześniejsze; dokładna data do potwierdzenia
- [x] Ustalono filtrowanie wyników według typu i prezentację kontekstu lokalizacji.  
  Data: ustalenie wcześniejsze; dokładna data do potwierdzenia
- [x] Ustalono nawigację po strukturze obiektu i ścieżkę kontekstu (breadcrumb).  
  Data: ustalenie wcześniejsze; dokładna data do potwierdzenia
- [x] Ustalono kierunek wykorzystania SQLite FTS5.  
  Data: ustalenie wcześniejsze; dokładna data do potwierdzenia
- [ ] Opracować szczegółowy ranking wyników.
- [ ] Zaimplementować wyszukiwanie globalne.
- [ ] Zaimplementować filtry i nawigację kontekstową.
- [ ] Dodać ostatnio otwierane elementy.
- [ ] Przygotować testy wyszukiwania.

# ETAP 13 — Użytkownicy i uprawnienia

- [x] Ustalono dwa podstawowe poziomy: Administrator i Użytkownik.  
  Data: 2026-12-20
- [x] Ustalono, że kontrolujący nie muszą być użytkownikami aplikacji.  
  Data: 2026-12-20
- [ ] Opracować model użytkowników i uprawnień.
- [ ] Zaimplementować logowanie.
- [ ] Zaimplementować role Administrator/Użytkownik.
- [ ] Zaimplementować kontrolę dostępu do operacji.
- [ ] Przygotować testy uprawnień.

# ETAP 14 — Raporty, testy i wydanie

- [ ] Opracować listę raportów wymaganych w MVP.
- [ ] Zaimplementować raporty terminów kontroli.
- [ ] Zaimplementować raport otwartych zaleceń.
- [ ] Zaimplementować raport wyników pomiarów.
- [ ] Przygotować testy jednostkowe i integracyjne wszystkich modułów.
- [ ] Przygotować testy przepływu całej kontroli od utworzenia do archiwizacji.
- [ ] Przygotować testy kopii zapasowych i odtwarzania.
- [ ] Przygotować instalator lub skrypt instalacyjny.
- [ ] Przygotować instrukcję użytkownika.
- [ ] Przeprowadzić testy na rzeczywistych przykładowych danych.
- [ ] Przygotować pierwsze stabilne wydanie MVP.

---

## Funkcje odłożone na później

- [ ] Automatyczne generowanie schematów jednokreskowych rozdzielnic.
- [ ] Rozbudowana biblioteka producentów i katalogów urządzeń.
- [ ] Zaawansowane raporty i analizy.
- [ ] Rozbudowane narzędzia CAD.
- [ ] Funkcje AI.
- [ ] Integracje z zewnętrznymi systemami, jeśli nie będą niezbędne do pracy lokalnej.

## Zasada prowadzenia TODO

Każdy punkt oznaczony jako wykonany programistycznie powinien mieć:
1. datę wykonania,
2. wskazanie modułu lub pliku,
3. test potwierdzający działanie.

Do czasu takiego potwierdzenia punkt oznacza wyłącznie zaakceptowane wymaganie, a nie gotową funkcję aplikacji.
