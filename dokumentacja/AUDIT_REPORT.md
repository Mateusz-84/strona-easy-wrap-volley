# AUDIT_REPORT – audyt volleykobylka.pl

Data: 2 grudnia 2026 · stan przed zmianami: `BASELINE_REPORT.md`

Skala priorytetu:
- **Wysoki** – blokuje zapisy, sponsorów albo pomiar.
- **Średni** – wyraźnie obniża skuteczność.
- **Niski** – kosmetyka lub efekt długoterminowy.

Kolumna „Status”:
- **Wdrożone** – zrobione w tym pakiecie zmian.
- **Klub** – wymaga materiałów albo decyzji klubu.
- **Później** – w planie na 90 dni.

## Podsumowanie ocen (1–10)

| Obszar | Ocena | Komentarz |
|---|---|---|
| UX | 8 | Jasne ścieżki: rodzic → Akademia, firma → biznes. Strony są długie, ale mają kotwice i FAQ. |
| UI | 8 | Spójna identyfikacja; drobne problemy kontrastu. |
| Mobile | 8 | Brak poziomego przewijania; na telefonie w Akademii jest pasek „Zadzwoń / Zapisz”. |
| SEO | 8 | Strona technicznie poprawna; brakuje treści (blog, strona dla firm). |
| Accessibility | 8 | 0 obrazów bez opisu, Lighthouse 96–100; kontrast w 3 miejscach. |
| Formularze | 8 | Walidacja i komunikaty są; sponsorowi brakuje obowiązkowego e-maila. |
| Sponsoring | 6 | Dobra struktura, ale brak zdjęć ekspozycji, opinii partnerów i PDF. |
| Akademia | 7 | Pełna informacja; brak zdjęć dzieci i cytatów rodziców na stronie. |
| Performance | 7 | LCP 3,3–4,5 s lokalnie; duży CSS (ok. 130 KB), część nieużywana na danej stronie. |
| Architektura informacji | 8 | Logiczny podział klub / Akademia / firmy. |
| Nawigacja | 8 | Czytelne menu, okruszki; link „Start” niejasny. |

## Lista problemów

| Nr | Obszar | Problem | Priorytet | Wpływ na biznes | Rekomendacja | Szacowany efekt | Status |
|---|---|---|---|---|---|---|---|
| A01 | Sponsoring | Brak zdjęć prawdziwej ekspozycji (MVP, grafiki, stroje) | Wysoki | Firma nie widzi, za co płaci | Sekcja „Jak promujemy sponsorów” ze zdjęciami z mediów klubu | Więcej zapytań z formularza | Wdrożone |
| A02 | Sponsoring | Argumenty i liczby w jednej sekcji, nagłówki nie mówią o korzyściach | Średni | Dłuższa droga do decyzji | Osobne sekcje: „Dlaczego Volley Kobyłka”, „Nasze liczby”, „Korzyści dla partnerów” | Szybsze zrozumienie oferty | Wdrożone |
| A03 | Sponsoring | Brak opinii partnerów | Wysoki | Brak dowodu od innych firm | Gotowa sekcja opinii, która pojawi się po wpisaniu cytatów (za zgodą partnerów) | Wyższe zaufanie | Wdrożone (czeka na cytaty – Klub) |
| A04 | Sponsoring | Brak oferty PDF | Średni | Firma nie ma czego przekazać wspólnikowi lub księgowej | Plik PDF wg `SPONSORSHIP_OFFER_PDF_STRUCTURE.md`; przycisk sam zamieni się w „Pobierz” | Więcej leadów, dłuższe „życie” oferty | Klub |
| A05 | Formularze | Formularz sponsora: e-mail nieobowiązkowy, pole „Osoba kontaktowa” | Średni | Trudniej wysłać ofertę po zgłoszeniu | Pola: Imię i nazwisko, Firma, Telefon, E-mail (obowiązkowe), Wiadomość + zainteresowanie | Pełne dane każdego leada | Wdrożone |
| A06 | Analityka | Brak pomiaru konwersji | Wysoki | Nie wiadomo, które kanały dają zapisy i sponsorów | Warstwa zdarzeń: formularze, telefon, e-mail; GA4 i Meta Pixel włączane jednym wpisem, po zgodzie użytkownika | Decyzje marketingowe na danych | Wdrożone (czeka na identyfikatory – Klub) |
| A07 | Accessibility | Kontrast: żółty tekst na niebieskiej belce (3,17:1) | Średni | Słabsza czytelność, minus w audytach | Ciemniejsze tło belki lub tekst | Zgodność z WCAG AA | Wdrożone |
| A08 | Accessibility | Kontrast etykiet „Poradnik” (4,39:1) i linków w stopce Akademii (3,8:1) | Niski | j.w. | Ciemniejszy niebieski i jaśniejsze linki | Zgodność z WCAG AA | Wdrożone |
| A09 | Nawigacja | Link „Start” w okruszkach nie mówi, dokąd prowadzi | Niski | Gorsza dostępność i SEO | Nazwa „Easy Wrap Volley” | Lighthouse SEO 100 na każdej stronie | Wdrożone |
| A10 | Akademia | Brak zdjęć i filmów z treningów dzieci | Wysoki | Rodzic nie widzi atmosfery zajęć | Zgody RODO, sesja z 2 treningów, rolka 30 s; ścieżka zdjęcia w `content.py` | Więcej zapisów na trening próbny | Klub |
| A11 | Akademia | Brak cytatów rodziców na stronie (jest ocena 5,0 w Google) | Średni | Słabszy dowód społeczny | 3 cytaty za zgodą + link do Google | Wyższa konwersja formularza | Klub |
| A12 | SEO | Brak bloga drużyny i treści dla firm | Średni | Mniej wejść z Google | Plan 30 artykułów (`SEO_STRATEGY.md`) | Ruch długoterminowy | Później |
| A13 | SEO | Krótkie profile zawodniczek (część niezaindeksowana) | Niski | Mniej stron w Google | Seria „Jak zaczynała” – 150–250 słów na profil | Więcej zaindeksowanych stron | Później |
| A14 | Performance | Jeden duży plik CSS dla wszystkich stron | Niski | Wolniejsze pierwsze wyświetlenie na słabym internecie | Podział CSS na część wspólną i części stron albo minifikacja w build.py | LCP krótszy o kilkaset ms | Później |
| A15 | Performance | Zdjęcia większe niż wyświetlane (Lighthouse: 26–62 KB do odzyskania) | Niski | j.w. | Warianty `srcset` dla zdjęć w kaflach i hero | Mniejszy transfer na telefonach | Później |
| A16 | Sponsoring | Brak transmisji/relacji jako stałego elementu oferty | Niski | Mniejsza wartość pakietów | Opisane jako relacje live w mediach klubu; transmisje dopisać, gdy klub będzie je prowadził | Lepsza wycena pakietów | Wdrożone (relacje) |
| A17 | CRO | Strona główna bez treści pod kaflami | Niski | Mniej SEO na adresie głównym | Zostaje – decyzja klubu: strona główna to tylko wybór | – | Bez zmian |

## Uwagi do pomiaru

Lighthouse był uruchamiany lokalnie, bez kompresji i cache serwera. Ocena Performance na hostingu będzie wyższa. Dostępność sprawdzono biblioteką axe-core (reguły WCAG 2 A/AA).
