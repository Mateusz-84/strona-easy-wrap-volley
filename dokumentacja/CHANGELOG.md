# CHANGELOG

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
