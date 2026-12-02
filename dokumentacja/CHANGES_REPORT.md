# CHANGES_REPORT – zmiany na volleykobylka.pl (grudzień 2026)

Zrzuty przed i po są w folderze `zrzuty/`. Na zrzutach „po” czerwona ramka, strzałka i numer pokazują zmianę. Numery zmian odpowiadają pozycjom z `AUDIT_REPORT.md`.

---

# ZMIANA 01
**Nazwa:** Kontrast górnej belki na stronach drużyny
**Opis:** Tło belki z linkami „volleykobylka.pl” i „Akademia Siatkówki Volley” zmienione z `#1C6FD1` na ciemniejszy `#0F4C96`. Kontrast żółtego tekstu wzrósł z 3,17:1 do ok. 5,7:1.
**Korzyść:** Spełnione WCAG 2 AA, lepsza czytelność na telefonie w słońcu. Audyt A07.
**Screenshot Before:** ![](zrzuty/before-Z01-belka.jpg)
**Screenshot After:** ![](zrzuty/after-Z01-belka.jpg)

# ZMIANA 02
**Nazwa:** Sekcja „Dlaczego Volley Kobyłka”
**Opis:** Na `biznes.html` sekcja „Drużyna 2. ligi kobiet” zastąpiona sekcją „Dlaczego Volley Kobyłka”. Zawiera opis klubu, trzy argumenty (ekspozycja lokalna i ogólnopolska, aktywne media, sport i dzieci) oraz linki do kadry, terminarza i Akademii.
**Korzyść:** Firma od razu widzi, dlaczego warto wejść we współpracę. Argumenty są wyżej na stronie. Audyt A02.
**Screenshot Before:** ![](zrzuty/before-Z02-dlaczego.jpg)
**Screenshot After:** ![](zrzuty/after-Z02-dlaczego.jpg)

# ZMIANA 03
**Nazwa:** Sekcja „Nasze liczby”
**Opis:** Liczby są w osobnej sekcji z nagłówkiem: miejsce w tabeli (pobierane automatycznie z danych ligi), zasięgi FB i IG, obserwujący, najlepszy post. Pod nimi źródło i okres danych.
**Korzyść:** Najmocniejsze dane są widoczne od razu, a nie ukryte w środku tekstu. Audyt A02.
**Screenshot Before:** ![](zrzuty/before-Z03-liczby.jpg)
**Screenshot After:** ![](zrzuty/after-Z03-liczby.jpg)

# ZMIANA 04
**Nazwa:** Sekcja „Korzyści dla partnerów” z ulgą sponsoringową
**Opis:** Sześć kart korzyści biznesowych: rozpoznawalność, ruch do firmy, CSR, relacje z klientami, employer branding i treści do kanałów partnera. Pod kartami ramka ulgi sponsoringowej 150% z dopiskiem o konsultacji z księgowym.
**Korzyść:** Oferta mówi językiem korzyści, a nie tylko „logo na stronie”. Audyt A02.
**Screenshot Before:** ![](zrzuty/before-Z04-korzysci.jpg)
**Screenshot After:** ![](zrzuty/after-Z04-korzysci.jpg)

# ZMIANA 05
**Nazwa:** Sekcja „Jak promujemy sponsorów”
**Opis:** Nowa sekcja z 7 kartami: koszulki meczowe, grafiki meczowe, MVP meczu, social media, relacje z meczów, banery i bandy, hala i telebim. Trzy karty mają prawdziwe zdjęcia z mediów klubu, zapisane na stałe w `img/promocja/`. Pod kartami przykład współpracy (fortisGO MVP: 14 publikacji, ponad 37 tys. wyświetleń). Wcześniej tej sekcji nie było – na zrzucie „przed” w tym miejscu zaczynał się schemat koszulki.
**Korzyść:** Firma widzi prawdziwą ekspozycję, a nie tylko obietnicę. Audyt A01, A16.
**Screenshot Before:** ![](zrzuty/before-Z05-promocja.jpg)
**Screenshot After:** ![](zrzuty/after-Z05-promocja.jpg)

# ZMIANA 06
**Nazwa:** Nowy formularz sponsora
**Opis:** Pola w kolejności: Imię i nazwisko, Firma, Telefon, E-mail (teraz obowiązkowy), „Co Cię interesuje”, Wiadomość, zgoda. Walidacja działa przy wysyłce i opuszczeniu pola, a komunikaty błędów są przy polach (na zrzucie „po” widać je po próbie wysłania pustego formularza). Komunikat sukcesu pokazuje się po wysłaniu. Przycisk „Zapytaj o pakiet” sam wybiera pakiet w formularzu.
**Korzyść:** Każdy lead ma e-mail, na który można wysłać ofertę PDF. Audyt A05.
**Screenshot Before:** ![](zrzuty/before-Z06-formularz-sponsora.jpg)
**Screenshot After:** ![](zrzuty/after-Z06-formularz-sponsora.jpg)

# ZMIANA 07
**Nazwa:** Nagłówek „Nasi partnerzy”
**Opis:** Na `biznes.html` sekcja logotypów nazywa się teraz „Nasi partnerzy” zamiast „Grają z nami”.
**Korzyść:** Jednoznaczny nagłówek, zgodny z zakresem sekcji z briefu.
**Screenshot Before:** ![](zrzuty/before-Z07-partnerzy.jpg)
**Screenshot After:** ![](zrzuty/after-Z07-partnerzy.jpg)

# ZMIANA 08
**Nazwa:** Kontrast etykiet poradników, linków w stopce i baneru aplikacji
**Opis:**
- etykieta „Poradnik”: kolor `#1C6FD1` → `#1559B0`, kontrast 4,39:1 → ponad 6:1,
- linki lokalne w stopce Akademii: wyższa nieprzezroczystość,
- opis baneru „Volley Kobyłka w telefonie”: jaśniejszy kolor.

**Korzyść:** axe-core: 0 błędów WCAG 2 A/AA na 4 głównych stronach. Lighthouse Accessibility 100. Audyt A08.
**Screenshot Before:** ![](zrzuty/before-Z08-poradniki-kontrast.jpg)
**Screenshot After:** ![](zrzuty/after-Z08-poradniki-kontrast.jpg)

# ZMIANA 09
**Nazwa:** Czytelna nazwa linku w menu
**Opis:** Pozycja menu „Start” (strona główna drużyny) nazywa się teraz „Strona drużyny”.
**Korzyść:** Użytkownik i Google wiedzą, dokąd prowadzi link (Lighthouse SEO: link-text). Audyt A09.
**Screenshot Before:** ![](zrzuty/before-Z09-menu.jpg)
**Screenshot After:** ![](zrzuty/after-Z09-menu.jpg)

# ZMIANA 10
**Nazwa:** Pomiar konwersji i baner zgody
**Opis:**
- **Zdarzenia:** `formularz_akademia`, `formularz_sponsor`, `klik_telefon`, `klik_email` trafiają do `dataLayer`. Po zgodzie także do GA4 (`gtag`) i Meta Pixel (`Lead`, `Contact`).
- **Baner zgody** („Akceptuję” / „Tylko niezbędne”) pojawia się dopiero, gdy w `content.py → ANALITYKA` wpisze się identyfikator. Dziś nic się nie ładuje i baner jest ukryty.
- **Zrzut „po”** pokazuje baner w trybie testowym (z identyfikatorem testowym).

**Korzyść:** Klub będzie wiedział, które kanały dają zapisy i sponsorów, zgodnie z RODO (skrypty dopiero po zgodzie). Audyt A06. Instrukcje: `GA4_IMPLEMENTATION.md`, `META_PIXEL_IMPLEMENTATION.md`.
**Screenshot Before:** brak – wcześniej strona nie mierzyła konwersji.
**Screenshot After:** ![](zrzuty/after-Z10-zgoda-analityka.jpg)

# ZMIANA 11
**Nazwa:** Sekcja opinii partnerów
**Opis:** Gotowy komponent „Co mówią nasi partnerzy”: do 3 kart z cytatem, podpisem i przyciskiem „Dołącz do partnerów klubu”. Pokazuje się dopiero po wpisaniu opinii z zgodą (`content.py → OPINIE_PARTNEROW`). Zrzut „po” to **wzór układu z tekstem zastępczym `[WZÓR]`** – tej treści nie ma na stronie.
**Korzyść:** Po zebraniu opinii dowód społeczny od firm pojawi się bez programowania. Audyt A03. Procedura: `PARTNER_TESTIMONIALS.md`.
**Screenshot Before:** brak – sekcji nie było.
**Screenshot After:** ![](zrzuty/after-Z11-opinie-partnerow.jpg)

---

## Zrzuty całych stron

| Strona | Przed | Po |
|---|---|---|
| Strona główna | `baseline-home.jpg` | `after-home.jpg` (bez zmian – decyzja klubu) |
| Dla firm | `baseline-sponsors.jpg` | `after-sponsors.jpg` |
| Akademia | `baseline-academy.jpg` | `after-academy.jpg` |
| Stopka | `baseline-footer.jpg` | `after-footer.jpg` |
| Menu (telefon) | `baseline-menu.jpg` | `after-menu.jpg` |
