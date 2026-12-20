# ZAŁOŻENIA PROJEKTU — EIEP

**Ewidencja Instalacji Elektrycznych i Protokoły Pomiarowe**

Wersja dokumentu: **1.0**  
Stan na dzień: **2026-12-20**

---

# 1. Cel projektu

EIEP jest lokalną aplikacją służącą do ewidencji obiektów i instalacji elektrycznych, prowadzenia kontroli i pomiarów, dokumentowania stanu technicznego instalacji oraz przygotowywania protokołów i dokumentacji pokontrolnej.

Aplikacja ma wspierać pracę elektryka od inwentaryzacji istniejącej instalacji, przez planowanie i wykonywanie pomiarów, aż po przygotowanie, zatwierdzenie i archiwizację dokumentacji.

Podstawowe cele:

- prowadzenie ewidencji obiektów i instalacji;
- odwzorowanie instalacji na szkicowych planach 2D;
- ewidencjonowanie rozdzielnic, obwodów, aparatów i punktów elektrycznych;
- prowadzenie historii kontroli i wyników pomiarów;
- monitorowanie terminów kontroli;
- ewidencjonowanie usterek, zaleceń i uwag;
- generowanie dokumentacji pomiarowej i pokontrolnej;
- zachowanie pełnej historii zmian i wcześniejszych wersji dokumentów.

Aplikacja nie ma być pełnym systemem CAD ani programem do projektowania instalacji od podstaw.

# 2. Charakter aplikacji i technologie

## 2.1. Charakter pracy

- Aplikacja działa lokalnie.
- Podstawowym założeniem jest możliwość pracy bez stałego dostępu do Internetu.
- Dane użytkownika są przechowywane lokalnie.
- Zdjęcia, plany i dokumenty są przechowywane w systemie plików, poza bazą danych.
- Interfejs i dokumentacja są przygotowywane w języku polskim.
- Daty prezentowane są w formacie RRRR-MM-DD.

## 2.2. Technologie

Backend:
- Python;
- FastAPI;
- SQLAlchemy 2;
- Alembic;
- Pydantic;
- Pytest.

Frontend:
- React;
- TypeScript.

Baza danych:
- SQLite;
- jedna baza dla lokalnej instalacji aplikacji;
- włączona obsługa kluczy obcych;
- tryb WAL.

Architektura:
- modularny monolit;
- logiczny podział na moduły;
- wspólna baza danych;
- możliwość rozwoju poszczególnych modułów bez konieczności przebudowy całego systemu.

Nie zakłada się bezrefleksyjnego przenoszenia całych rozwiązań z OpenECraft. Można wykorzystać sprawdzone koncepcje, jeżeli będą pasowały do zakresu i architektury EIEP.

# 3. Podstawowa struktura ewidencji

Hierarchia ewidencji:

1. Obiekt.
2. Budynek.
3. Kondygnacja.
4. Pomieszczenie.
5. Elementy instalacji elektrycznej.

Niezależnie od struktury budynków aplikacja obsługuje infrastrukturę zewnętrzną, m.in.:

- teren;
- parkingi;
- drogi i ścieżki;
- ogrodzenia;
- przyłącza;
- instalacje zewnętrzne;
- oświetlenie parkingów;
- gniazda i punkty elektryczne w altanach oraz innych obiektach zewnętrznych.

Obiekt może zawierać więcej niż jeden budynek i więcej niż jedną rozdzielnicę.

## 3.1. Monitorowanie obiektu

Każdy obiekt może mieć włączone lub wyłączone monitorowanie terminów kontroli.

Wyłączenie monitorowania:
- nie usuwa obiektu;
- nie usuwa dokumentacji;
- nie usuwa historii;
- wyłącza przypomnienia i uwzględnianie obiektu w zestawieniach terminów.

Ponowne włączenie monitorowania przywraca uwzględnianie obiektu w monitorowaniu terminów.

# 4. Moduł planów 2D i inwentaryzacji

Moduł 2D służy do szybkiego szkicowania istniejącego układu pomieszczeń i rozmieszczania elementów instalacji elektrycznej.

Nie jest to pełny CAD.

Założenia:
- geometria ma być wystarczająca do rozmieszczenia punktów elektrycznych;
- nie ma potrzeby dokładnego modelowania grubości ani rodzaju ścian;
- podstawowa siatka pomocnicza ma krok 1 m;
- pomieszczenia można przesuwać;
- pomieszczenia można łączyć przez wskazanie wspólnych ścian;
- nie przewiduje się na obecnym etapie ewidencjonowania mebli i przeszkód;
- można wykorzystać podkład graficzny lub PDF;
- widoczność podkładu można włączać i wyłączać;
- moduł ma działać bez AI i bez konieczności korzystania z LiDAR.

Rozważane formaty importu:
- DXF;
- DWG;
- PDF;
- PNG;
- JPG.

Ostateczny zakres obsługiwanych formatów i sposób ich importowania wymaga doprecyzowania technicznego.

## 4.1. Punkty elektryczne na planie

Punkty rozmieszczone na planie są powiązane z ewidencją instalacji.

Zasady:
- numeracja punktów jest prowadzona osobno w każdym pomieszczeniu;
- pierwsze gniazdo jest numerowane od punktu najbliższego drzwi po lewej stronie;
- kolejne punkty są numerowane zgodnie z ruchem wskazówek zegara;
- dopuszczalne jest stosowanie oznaczeń ze znakiem ukośnika;
- jeden punkt może należeć tylko do jednego obwodu;
- w jednym pomieszczeniu mogą znajdować się punkty z różnych obwodów.

Identyfikator wewnętrzny punktu jest niezależny od oznaczenia widocznego dla użytkownika. Zmiana oznaczenia nie może powodować utraty historii pomiarów i kontroli.

## 4.2. Trasy kablowe

Aplikacja umożliwia powiązanie tras kablowych z obwodami i rozdzielnicami.

Model instalacji powinien uwzględniać różny poziom dokładności inwentaryzacji. Nie wszystkie trasy muszą być znane z taką samą precyzją.

Należy zachować możliwość archiwizacji stanu instalacji sprzed modernizacji.

# 5. Model instalacji elektrycznej

Podstawowe elementy modelu:

- rozdzielnice;
- źródła zasilania;
- aparaty elektryczne;
- obwody;
- przewody i trasy kablowe;
- punkty elektryczne;
- pomieszczenia i lokalizacje.

## 5.1. Rozdzielnice

Rozdzielnica posiada co najmniej:
- oznaczenie, np. RG, RP1, RE;
- nazwę;
- lokalizację;
- źródło zasilania;
- rodzaj sieci;
- napięcie znamionowe;
- prąd znamionowy;
- stopień ochrony IP;
- opcjonalnie producenta i typ;
- zdjęcie całej rozdzielnicy;
- uwagi.

Rozdzielnica może mieć więcej niż jedno źródło zasilania.

Źródło zasilania w MVP jest opisywane jako prosta pozycja zawierająca:
- rodzaj lub nazwę źródła;
- oznaczenie;
- rolę: podstawowe, rezerwowe lub dodatkowe;
- opcjonalne uwagi.

Jeżeli źródłem jest inna rozdzielnica, można ją wskazać z istniejącego rejestru.

Dopuszcza się powiązanie z układem SZR, ale nie zakłada się rozbudowanej automatyzacji tego układu w MVP.

Rozdzielnica może zasilać inną rozdzielnicę.

## 5.2. Obwody

Obwód może zawierać:
- oznaczenie i nazwę;
- rozdzielnicę zasilającą;
- typ obwodu;
- typ przewodu;
- przekrój;
- liczbę żył;
- zabezpieczenie nadprądowe;
- zabezpieczenie różnicowoprądowe;
- układ sieci;
- przypisane punkty;
- wyniki pomiarów;
- uwagi.

Dane nieznane mogą pozostać puste. Brak danych nie może blokować zapisu obwodu ani wykonania pomiaru.

## 5.3. Punkty elektryczne

Punkt elektryczny jest trwałym elementem ewidencji.

Może być powiązany z:
- pomieszczeniem;
- obwodem;
- rozdzielnicą pośrednio przez obwód;
- planem 2D;
- wynikami pomiarów;
- historią kontroli.

Punkt może zostać:
- wyłączony z użytkowania;
- zdemontowany;
- zastąpiony innym punktem.

Nie należy fizycznie usuwać punktów, które mają historię. Wymiana punktu powinna zachować powiązanie z poprzednim elementem.

## 5.4. Szablony

W MVP przewiduje się szablony:
- obwodów;
- punktów elektrycznych.

Szablon ułatwia wprowadzanie powtarzalnych danych, ale nie ogranicza możliwości edycji konkretnego elementu.

# 6. Rozdzielnice i aparatura

Aparaty są przechowywane jako osobne rekordy.

Podstawowe kategorie:
- wyłącznik główny;
- rozłącznik;
- wyłącznik nadprądowy;
- wyłącznik różnicowoprądowy RCD;
- wyłącznik różnicowoprądowy z członem nadprądowym RCBO;
- ogranicznik przepięć SPD;
- stycznik;
- bezpiecznik;
- inne.

Wspólne dane aparatu:
- oznaczenie;
- rodzaj;
- producent;
- model;
- liczba biegunów;
- prąd znamionowy;
- napięcie znamionowe;
- uwagi.

W zależności od rodzaju aparatu mogą być wymagane dodatkowe dane, np.:
- charakterystyka i zdolność zwarciowa wyłącznika nadprądowego;
- typ RCD, prąd różnicowy i zwłoka czasowa;
- parametry RCBO;
- parametry SPD;
- kategoria użytkowania rozłącznika;
- charakterystyka bezpiecznika.

## 6.1. Biblioteka aparatów

Aplikacja posiada bibliotekę typów aparatów.

Wybór pozycji z biblioteki może uzupełnić dane konkretnego aparatu. Użytkownik może jednak zmienić dane tej instancji.

Zmiana wpisu w bibliotece nie może automatycznie zmieniać wcześniej zapisanych aparatów.

## 6.2. Dokumentacja fotograficzna rozdzielnic

W ewidencji przechowywane są zdjęcia całych rozdzielnic przedstawiające ich stan AS-IS w chwili kontroli.

Nie przewiduje się w MVP wykonywania zdjęć każdego pojedynczego aparatu.

Automatyczne generowanie schematów jednokreskowych rozdzielnic jest funkcją przewidzianą na późniejszy etap.

# 7. Elektrycy i kwalifikacje

Aplikacja posiada rejestr elektryków.

Dane mogą obejmować:
- imię i nazwisko;
- dane kontaktowe;
- rodzaj kwalifikacji;
- zakres kwalifikacji;
- numer świadectwa;
- datę uzyskania;
- datę ważności;
- uwagi.

Jedna osoba może mieć wiele kwalifikacji.

Osoby nie usuwa się z rejestru fizycznie. Można ją dezaktywować, zachowując historię.

## 7.1. Skład zespołu kontrolującego

Kontrola może być wykonywana przez jedną osobę lub przez kilka osób.

Nie narzuca się obowiązkowych ról w zespole.

Można:
- dodawać osoby;
- usuwać osoby ze składu;
- zmieniać skład do momentu wygenerowania dokumentu;
- wskazać osobę bezpośrednio w kontroli, nawet jeśli nie ma jej w rejestrze.

Kontrolujący nie musi posiadać konta w EIEP.

Podczas generowania dokumentu dane osób kontrolujących są zapisywane w migawce dokumentu. Późniejsze zmiany w rejestrze nie mogą zmieniać danych w już wygenerowanym dokumencie.

# 8. Mierniki

Aplikacja posiada rejestr mierników.

Dane miernika obejmują:
- nazwę i typ;
- producenta;
- model;
- numer seryjny lub identyfikacyjny;
- dostępne funkcje pomiarowe;
- zakresy pomiarowe;
- historię wzorcowania lub sprawdzeń metrologicznych.

Wynik pomiaru powinien być powiązany z miernikiem użytym do jego wykonania.

Dane miernika i jego historia powinny być zachowane również po wycofaniu go z użytkowania.

# 9. Pomiary

Podstawowy zakres pomiarów obejmuje:

1. Rezystancję izolacji.
2. Impedancję pętli zwarcia.
3. Parametry zadziałania RCD — prąd i czas.
4. Ciągłość przewodów ochronnych PE.
5. Pomiary związane z PWP.
6. Pomiary oświetlenia awaryjnego.

## 9.1. Punkty pomiarowe i wyniki

Należy rozdzielić:
- stały punkt pomiarowy w ewidencji instalacji;
- wynik pomiaru wykonany w konkretnej kontroli.

Ten sam punkt może być mierzony wielokrotnie w kolejnych kontrolach. Historia wyników pozostaje zachowana.

Każdy pomiar jest osobnym rekordem.

Pomieszczenie i obwód są niezależnymi polami. Pozwala to obsługiwać pomieszczenia, w których znajdują się punkty należące do różnych obwodów.

## 9.2. Dodawanie podobnego punktu

Funkcja dodawania podobnego punktu:
- kopiuje dane opisowe poprzedniego punktu;
- zachowuje domyślne pomieszczenie i obwód;
- zwiększa automatycznie numer w opisie, np. „gniazdo 1” → „gniazdo 2”;
- nie kopiuje starych wyników pomiarowych;
- nie kopiuje starej oceny.

## 9.3. Pomiary RCD i pętli zwarcia

Dla jednego urządzenia można wprowadzić wiele punktów pomiarowych.

Aplikacja powinna prezentować wyniki oraz wskazywać wynik najsłabszy.

Dla urządzenia RCD przewiduje się jeden wynik próby przyciskiem TEST.

## 9.4. Ocena wyników

Status pojedynczego wyniku:
- zgodny;
- niezgodny;
- nieoceniony;
- niezmierzony.

Ocena jest prowadzona na trzech poziomach:

1. Wynik pojedynczego pomiaru.
2. Element instalacji.
3. Cała kontrola.

Aplikacja może wspierać ocenę, prezentować wyniki i wskazywać problemy, ale ostateczna ocena całej instalacji należy do osoby kontrolującej.

Nie należy automatycznie narzucać końcowego werdyktu na podstawie pojedynczych wyników.

# 10. PWP i oświetlenie awaryjne

Zakres MVP obejmuje PWP oraz oświetlenie awaryjne.

## 10.1. PWP

Moduł powinien umożliwiać:
- ewidencję elementów i urządzeń związanych z PWP;
- zapis wyników kontroli;
- zapis stwierdzonych nieprawidłowości;
- powiązanie wyników z kontrolą;
- przygotowanie dokumentacji PWP.

Szczegółowy formularz i zestaw danych pomiarowych wymagają dopracowania.

## 10.2. Oświetlenie awaryjne

Moduł powinien umożliwiać:
- ewidencję opraw;
- lokalizowanie opraw i punktów pomiarowych;
- pomiary natężenia oświetlenia;
- pomiary czasu podtrzymania zasilania;
- zapisywanie wyników dla poszczególnych punktów;
- prezentowanie punktów na mapie lub planie.

# 11. Kontrole i przeglądy

Kontrola może być:
- pełna;
- częściowa;
- po naprawie lub modernizacji;
- o zakresie zdefiniowanym indywidualnie.

Zakres kontroli wynika ze zlecenia.

Kontrola częściowa po naprawie obejmuje elementy objęte naprawą oraz elementy, których stan lub działanie zależą od naprawianego zakresu.

## 11.1. Migawka zakresu kontroli

Każda kontrola posiada własny, niezmienny zakres.

Zakres może obejmować:
- obiekty;
- budynki;
- kondygnacje;
- pomieszczenia;
- rozdzielnice;
- obwody;
- punkty;
- aparaty;
- rodzaje wykonywanych pomiarów.

Późniejsze zmiany w ewidencji nie mogą zmieniać historycznego zakresu zakończonej kontroli.

## 11.2. Terminy

Przyjęte założenia monitorowania:
- kontrole pełne — okres nie dłuższy niż 5 lat;
- kontrole roczne — okres nie dłuższy niż 1 rok;
- terminy obu rodzajów kontroli są monitorowane niezależnie;
- kontrola częściowa nie przesuwa automatycznie terminu kontroli pełnej.

Terminy powinny być wyliczane i prezentowane niezależnie od statusu technicznego instalacji.

Szczegółowe zasady prawne i wyjątki dotyczące terminów należy weryfikować w odpowiednich przepisach i nie należy ich zastępować samymi założeniami aplikacji.

## 11.3. Szablony kontroli

Użytkownik może korzystać z gotowych szablonów zakresów kontroli.

Szablony mają przyspieszać tworzenie kontroli, ale nie mogą ograniczać możliwości przygotowania zakresu indywidualnego.

# 12. Usterki, zalecenia i uwagi

Aplikacja rozróżnia trzy kategorie zapisów:

1. Niezgodności i usterki.
2. Zalecenia eksploatacyjne.
3. Uwagi.

Nie każda uwaga jest usterką. Nie każda usterka musi mieć przypisane zalecenie.

Zapis może zawierać:
- opis;
- lokalizację;
- powiązany element instalacji;
- powiązane wyniki pomiarów;
- stopień istotności;
- zalecany sposób usunięcia;
- zdjęcia;
- historię zmian.

## 12.1. Rejestr realizacji zaleceń

Statusy:
- otwarte;
- w realizacji;
- zgłoszone jako wykonane;
- zweryfikowane/zamknięte.

Zgłoszenie wykonania nie jest równoznaczne z potwierdzeniem wykonania.

Zamknięcie wymaga weryfikacji.

Otwarte zalecenia powinny być prezentowane podczas kolejnej kontroli.

Zamknięcie zalecenia nie usuwa go z dokumentacji historycznej kontroli, w której zostało stwierdzone.

# 13. Dokumentacja fotograficzna

Zdjęcia są przechowywane w oryginalnej jakości w archiwum plików.

Dokument fotograficzny może zawierać wybrane zdjęcia w jakości i rozmiarze odpowiednim do dokumentu PDF.

Każde zdjęcie może mieć:
- opis;
- lokalizację;
- datę;
- kategorię;
- powiązanie z elementem instalacji;
- powiązanie z usterką lub zaleceniem.

Kategorie zdjęć:
- inwentaryzacyjne;
- z kontroli;
- dokumentujące usterki;
- dokumentujące usunięcie usterki.

Dopuszcza się zdjęcia przed i po naprawie.

Dokumentacja fotograficzna jest osobnym dokumentem, a nie wyłącznie załącznikiem do protokołu głównego.

# 14. Dokumenty i obieg zatwierdzania

Dokumentacja jest generowana na podstawie danych zapisanych w EIEP.

Punktem wyjścia dla szablonów są dokumenty DOCX. Dopuszcza się wykorzystanie arkuszy XLSX do tabel pomiarowych i przygotowanie końcowego PDF z wykorzystaniem treści z różnych dokumentów źródłowych.

## 14.1. Rodzaje dokumentów

Przewiduje się:
- protokół główny kontroli;
- protokoły pomiarowe;
- protokół RCD;
- dokumentację PWP;
- dokumentację oświetlenia awaryjnego;
- dokument zaleceń i uwag;
- dokumentację fotograficzną;
- dodatkowe załączniki i grafiki.

## 14.2. Elastyczny obieg dokumentów

Obieg dokumentów ma być konfigurowalny.

Przykładowe etapy:
1. Przygotowanie kontroli.
2. Wykonanie pomiarów.
3. Uzupełnienie danych.
4. Weryfikacja.
5. Generowanie dokumentów.
6. Zatwierdzenie.
7. Archiwizacja.

Generowanie dokumentu nie oznacza jego zatwierdzenia.

Każde ponowne generowanie tworzy nową wersję. Poprzednie wersje pozostają dostępne.

Dokument zachowuje migawkę danych, na podstawie których został wygenerowany, w tym skład osób kontrolujących.

Zmiana danych po wygenerowaniu dokumentu nie może po cichu zmieniać jego treści. Nowa treść wymaga wygenerowania nowej wersji.

# 15. Historia i archiwizacja

Historia jest prowadzona na poziomie:
- obiektu;
- budynku;
- pomieszczenia;
- rozdzielnicy;
- obwodu;
- punktu;
- aparatu;
- kontroli;
- pomiaru;
- usterki i zalecenia;
- dokumentu.

Dane historyczne nie powinny być fizycznie usuwane, jeżeli mają znaczenie dla wcześniejszych kontroli lub dokumentów.

Każda kontrola zachowuje swój historyczny stan zakresu i wyniki.

Każdy wygenerowany dokument zachowuje swoją wersję i dane źródłowe.

# 16. Wyszukiwanie i nawigacja

Wyszukiwanie globalne obejmuje:
- obiekty;
- budynki;
- kondygnacje;
- pomieszczenia;
- rozdzielnice;
- obwody;
- punkty;
- pomiary;
- kontrole;
- zalecenia;
- dokumenty;
- elektryków;
- mierniki.

Wyszukiwanie powinno obsługiwać dopasowanie fragmentów i początków nazw, filtrowanie według rodzaju wyniku oraz prezentowanie kontekstu lokalizacji.

Użytkownik powinien móc przejść z wyniku wyszukiwania do właściwego elementu w strukturze obiektu.

Kierunek techniczny: SQLite FTS5.

# 17. Użytkownicy i uprawnienia

W MVP przewiduje się dwa poziomy użytkowników:
- Administrator;
- Użytkownik.

Nie przewiduje się rozbudowanego systemu ról i uprawnień na tym etapie.

Osoby wykonujące pomiary i podpisujące dokumentację nie muszą posiadać konta w EIEP. Ich dane są przechowywane w rejestrze elektryków albo bezpośrednio w konkretnej kontroli.

# 18. Dashboard i status obiektu

Dashboard powinien prezentować najważniejsze informacje o stanie obiektów.

Przewidywane statusy:
- aktualny;
- zbliżający się termin kontroli;
- termin przekroczony;
- wymaga działań;
- kontrola w toku.

Status obiektu jest wyliczany na podstawie danych, ale należy prezentować osobno:
- terminowość kontroli;
- ocenę techniczną;
- otwarte zalecenia.

Nie należy sprowadzać tych trzech informacji do jednego, niejednoznacznego statusu.

# 19. Zasady projektowe

1. Historia jest ważniejsza niż możliwość fizycznego usuwania danych.
2. Identyfikator wewnętrzny nie zależy od oznaczenia widocznego dla użytkownika.
3. Brak danych nie oznacza wartości zero.
4. Dane historyczne kontroli nie mogą zmieniać się wskutek późniejszej edycji ewidencji.
5. Dokumenty są wersjonowane i zachowują dane źródłowe.
6. Generowanie dokumentu i jego zatwierdzanie to osobne czynności.
7. Zakres kontroli może być pełny, częściowy lub indywidualny.
8. Szablony przyspieszają pracę, ale nie mogą ograniczać elastyczności.
9. Aplikacja wspiera ocenę techniczną, ale nie zastępuje odpowiedzialności osoby kontrolującej.
10. Moduł 2D służy do inwentaryzacji i szkicowania, a nie do pełnego projektowania CAD.
11. Funkcje powinny być rozwijane modułowo, bez niepotrzebnego komplikowania MVP.

# 20. Zakres poza MVP

Na późniejsze etapy pozostawia się:
- automatyczne generowanie schematów jednokreskowych rozdzielnic;
- rozbudowaną bibliotekę producentów i katalogów urządzeń;
- zaawansowane raporty i analizy;
- pełne funkcje CAD;
- funkcje AI;
- rozbudowane integracje zewnętrzne.

---

**Dokument opisuje zaakceptowane założenia funkcjonalne i techniczne projektu. Szczegółowy podział prac, status realizacji i daty wykonania znajdują się w pliku `TODO.md`.**
