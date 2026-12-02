# BASELINE_REPORT – stan strony volleykobylka.pl przed zmianami

Data: 2 grudnia 2026 · wersja kodu: `af42a72` (GitHub, gałąź `main`)
Zrzuty: folder `dokumentacja/zrzuty/`, pliki `baseline-*.jpg`

| Plik | Co pokazuje |
|---|---|
| `baseline-home.jpg`, `baseline-home-mobile.jpg` | strona główna (komputer 1440 px, telefon 390 px) |
| `baseline-sponsors.jpg`, `baseline-sponsors-mobile.jpg` | strona dla firm `biznes.html` |
| `baseline-academy.jpg`, `baseline-academy-mobile.jpg` | strona Akademii `akademia.html` |
| `baseline-footer.jpg` | stopka części klubowej |
| `baseline-menu.jpg` | rozwinięte menu na telefonie |

## 1. Opis stanu obecnego

Strona to statyczny serwis generowany skryptem Pythona (`build.py`, `szablony.py`, `content.py`) do folderu `strona/`. GitHub Actions przebudowuje go i publikuje po każdej zmianie oraz kilka razy dziennie, gdy pobiera dane ze związków (terminarz, wyniki, tabela) i posty z Facebooka.

Serwis ma trzy wejścia:

1. **Strona główna** – dwa kafle na cały ekran: „Akademia Siatkówki Volley” (dla rodziców) i „Volley & Biznes” (drużyna 2. ligi i firmy). Poza kaflami nie ma żadnych treści – to świadoma decyzja klubu.
2. **Część drużyny** (Easy Wrap Volley Kobyłka): aktualności, kadra, terminarz i wyniki, tabela, profile zawodniczek, strony meczów, strona dla firm `biznes.html`.
3. **Część Akademii**: `akademia.html` z formularzem zapisu na trening próbny, poradniki dla rodziców, strony lokalne (Kobyłka, Wołomin, Marki, Zielonka, Radzymin).

## 2. Mocne strony

- **Treść odpowiada na pytania rodzica:** dla kogo, gdzie, kiedy, ile kosztuje, kto prowadzi, jak zacząć. Do tego kilkanaście pytań i odpowiedzi w FAQ.
- **Bezpieczeństwo dzieci jest pokazane:** Standardy Ochrony Małoletnich z wersją dla dzieci i telefonem zaufania.
- **Formularz Akademii** ma walidację, komunikaty błędów, komunikat sukcesu i pole „Skąd wiesz o Akademii?” do mierzenia kanałów.
- **Strona dla firm** pokazuje liczby z Meta Business Suite, ulgę sponsoringową 150%, rysunek koszulki i hali z miejscami na logo, 4 pakiety, formularz i logotypy partnerów.
- **Dane aktualizują się same:** terminarz, wyniki, tabela, karta najbliższego meczu i aktualności z Facebooka.
- **SEO techniczne:** unikalne tytuły i opisy, dane strukturalne (SportsTeam, SportsClub, SportsEvent, FAQPage), mapa strony, IndexNow, strony lokalne dla 5 miast.
- **Dostępność:** przycisk powiększania tekstu, link „Przejdź do treści”, opisy alternatywne wszystkich zdjęć (0 obrazów bez `alt`), Lighthouse Accessibility 96–100.

## 3. Słabe strony

- Strona dla firm nie pokazuje **zdjęć prawdziwej ekspozycji** (MVP, grafiki meczowe, stroje). Jest tylko schemat.
- **Brak opinii partnerów** – dla firmy to najmocniejszy dowód.
- **Brak analityki konwersji:** jest tylko licznik wejść. Nie wiadomo, ile osób wysyła formularze i klika telefon albo e-mail.
- **Brak zdjęć z treningów Akademii** (wymagają zgód rodziców).
- **Brak oferty PDF** do pobrania. Przycisk otwiera e-mail z prośbą o ofertę.

## 4. Problemy UX

- Na stronie dla firm argumenty („Dlaczego warto”) i liczby są w jednej długiej sekcji, a nagłówki nie mówią wprost, co firma zyskuje.
- Formularz sponsora ma pole „Osoba kontaktowa”. Lepiej wprost „Imię i nazwisko”, a e-mail nie jest obowiązkowy, więc trudniej wysłać ofertę.

## 5. Problemy UI

- **Niski kontrast** (axe, WCAG 2 AA):
  - żółty tekst na niebieskiej belce u góry stron drużyny: 3,17:1, wymagane 4,5:1,
  - etykiety „Poradnik” na kartach Akademii: 4,39:1,
  - linki lokalne w stopce Akademii: 3,8:1.
- W okruszkach link „Start” nie mówi, dokąd prowadzi (Lighthouse: link-text).

## 6. Problemy CRO

- Brak dowodu społecznego od firm (opinie, case study ze zdjęciem).
- Brak pomiaru konwersji: nie da się porównać kanałów ani ocenić zmian.
- CTA „Poproś o ofertę PDF” wymaga napisania e-maila. Gotowy plik do pobrania obniżyłby próg.

## 7. Problemy SEO

- Strona dla firm ma tylko jedną frazę w tytule („sponsoring siatkówki Kobyłka”). Brakuje treści pod „sponsoring sportu Wołomin” i „reklama na koszulkach siatkarskich”.
- Brak bloga z regularnymi wpisami. Są poradniki Akademii, ale nie ma treści o drużynie i dla firm.
- Profile zawodniczek są krótkie (Google część z nich wykrył, ale nie zindeksował).

## 8. Pomiar techniczny (Lighthouse 12, lokalny serwer, komputer)

| Strona | Performance | Accessibility | Best practices | SEO | LCP | CLS |
|---|---|---|---|---|---|---|
| Strona główna | 90 | 100 | 96 | 100 | 3,3 s | 0,008 |
| Akademia | 88 | 96 | 96 | 100 | 3,3 s | 0,003 |
| Dla firm | 77 | 96 | 96 | 92 | 4,5 s | 0,024 |

Pomiar lokalny jest bez kompresji i pamięci podręcznej serwera. Na hostingu wynik Performance będzie wyższy. Błąd w konsoli to zablokowany w środowisku testowym licznik wejść, a nie błąd strony.
