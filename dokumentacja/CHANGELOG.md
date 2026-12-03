# CHANGELOG

## [2026.12.3] – 3 grudnia 2026

### feat
- Nowa strona główna volleykobylka.pl (wariant C): hero z trzema przyciskami, zasięg mediów (868 tys. wyświetleń), pasek Akademii, „Jak promujemy partnerów” (8 form), partnerzy w trzech piętrach, formularz „Porozmawiajmy o współpracy”, sekcja „2 Liga Kobiet” z aktualną pozycją w tabeli, aktualności (3) i stopka „VOLLEY & BIZNES”.
- Kamienie milowe i opinie rodziców/zawodniczek: sekcje gotowe, pokażą się dopiero po wpisaniu potwierdzonych danych (`content.py → KAMIENIE_MILOWE`, `OPINIE_GLOWNA`).
- `content.py → STRONA_GLOWNA_C`: teksty hero i paska Akademii, obietnica czasu odpowiedzi dla firm (`odpowiedz_firmom`, domyślnie bez obietnicy).

### feat – Volley & Biznes (`biznes.html`, wdrożenie lokalne, czeka na „zaktualizuj na stronie”)
- Nowa strona dla firm w układzie strony głównej (ten sam nagłówek i stopka): Hero z przyciskiem „Porozmawiajmy o współpracy” i linkiem „Zobacz, jak promujemy”, zasięgi (duża liczba 868 tys. z animacją tylko przy pierwszym wejściu w widok, lista sprawdzonych faktów, źródło danych), osiem kart „Jak promujemy naszych partnerów” (zdjęcia i grafiki klubu, korzyść dla partnera, pasek z przyciskiem), partnerzy w trzech piętrach, pięć poziomów współpracy (bez cen i pakietów), formularz z trzema krokami „Jak wygląda rozmowa”, przycisk przyklejony na telefonie (po Hero, znika przy formularzu).
- Partnerzy: etykiety „Partner Główny / Partnerzy Strategiczni / Partnerzy Klubu”; logo z linkiem do strony partnera w nowej karcie (podpis „Odwiedź stronę partnera ↗” po najechaniu lub fokusie, nazwa dla czytników ekranu); logo VEXAR bez linku (brak strony); piętra wchodzą kolejno, raz; bez animacji przy ustawieniu „ogranicz ruch”.
- Formularz „Porozmawiajmy o współpracy” (strona dla firm i główna): pola Imię i nazwisko, Firma, Telefon, E-mail (wymagane), Wiadomość (opcjonalnie), zgoda; komunikat po wysłaniu: „Dziękujemy za kontakt. Skontaktujemy się z Państwem w ciągu 24 godzin roboczych.” Przy awarii wysyłki pokazuje e-mail klubu (nie telefon Akademii). Pod formularzem tylko e-mail, dopóki klub nie poda numeru (`KLUB["telefon"]`).
- Nowe zdarzenie analityczne `klik_cta_wspolpraca` (miejsce: hero / po-promocji / przycisk-przyklejony); `formularz_sponsor` zostaje jako zdarzenie konwersji formularza firm.
- `content.py`: `PROMOCJA` (8 form), `POZIOMY_WSPOLPRACY`, `KROKI_WSPOLPRACY`, rozszerzone `ZASIEGI` (liczba łączna, `wydarzenia` i `kibice_srednio` – ukryte, dopóki klub nie poda liczb).

### change
- Język: „partner”, „współpraca”, „promocja firmy” zamiast „sponsor/sponsoring” w widocznych tekstach strony głównej i strony dla firm, w menu i stopkach, w FAQ, w opisie strony „O klubie” i w plakietce „Partner meczu”. Zostało tylko w archiwalnej aktualności „Easy Wrap sponsorem tytularnym” i w polityce prywatności (sformułowanie prawne).
- Usunięte ze strony dla firm: pakiety z cenami, rysunki stref (SVG), przycisk oferty PDF, formularz z listą pakietów oraz nieużywane style i skrypty po starej stronie.
- Ramka „Ulga sponsoringowa: rozlicz 150% kosztu” wraca na stronę dla firm (decyzja klubu) jako osobna sekcja `#ulga` po poziomach współpracy; tekst doprecyzowany: ulga dotyczy współfinansowania działalności sportowej klubu w zamian za promocję marki (art. 26ha PIT, art. 18ee CIT), z zastrzeżeniem o konsultacji z księgowym.
- Stopka strony dla firm nie pokazuje telefonu ani e-maila Akademii.
- Meta opis `biznes.html` zawiera słowo „sponsoring” (decyzja klubu, żeby firmy znajdowały stronę w Google); widoczne teksty strony nadal mówią „partner” i „współpraca”. Meta tytuł bez zmian.

## [2026.12.2] – 2 grudnia 2026

### sponsors
- Strona `biznes.html`: nowe sekcje „Dlaczego Volley Kobyłka”, „Nasze liczby”, „Korzyści dla partnerów” i „Jak promujemy sponsorów” (7 kanałów, 3 prawdziwe zdjęcia z mediów klubu).
- Gotowa sekcja „Co mówią nasi partnerzy”. Pokazuje się po wpisaniu opinii z zgodą.
- Logotypy pod nagłówkiem „Nasi partnerzy”.
- Formularz sponsora: Imię i nazwisko, Firma, Telefon, E-mail (obowiązkowy), Wiadomość.
- `build.py` kopiuje plik oferty PDF (`content.py → OFERTA_PDF`) na stronę, a przycisk zmienia się wtedy w „Pobierz”.

### analytics
- Zdarzenia konwersji: `formularz_akademia`, `formularz_sponsor`, `klik_telefon`, `klik_email` (do `dataLayer`, GA4 i Meta Pixel).
- Baner zgody na cookies. Pojawia się tylko, gdy skonfigurowano GA4 lub Pixel.
- Konfiguracja w `content.py → ANALITYKA` (domyślnie wyłączona).

### fix
- Kontrast WCAG AA: belka na stronach drużyny, etykiety poradników, linki w stopce Akademii, baner aplikacji.
- Pozycja menu „Start” → „Strona drużyny”.

### docs
- Folder `dokumentacja/`: raport stanu wyjściowego, audyt, oferta sponsorska, struktura PDF, opinie partnerów, GA4, Meta Pixel, SEO, raport zmian, raport końcowy, zrzuty przed i po.

## [2026.12.1] – 1 grudnia 2026

### feat
- Formularz Akademii: pola jak w zgłoszeniach (imię córki, rok urodzenia, telefon, e-mail, „Skąd wiesz o Akademii?”, „Kiedy chcecie zacząć?”, dodatkowe informacje).
- Strona główna: tylko dwa kafle wyboru (Akademia / Volley & Biznes).
- Strona `biznes.html` zastępuje `sponsorzy.html` (przekierowanie ze starego adresu).
