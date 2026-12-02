# Struktura oferty PDF – 12 stron

**Format:** A4 poziomo (297 × 210 mm). Plik do wysyłki ma mieć do 5 MB, wersja do druku 300 dpi.
**Kolory:** granat `#002F6C`, ciemny granat `#001A3F`, żółty `#FFC72C`, niebieski Akademii `#1C6FD1`.
**Czcionki:** Bebas Neue (nagłówki), Barlow Condensed (tekst) – te same co na stronie.
**Na każdej stronie:**
- stopka: „Volley Kobyłka · Oferta sponsorska 2026/27 · volleykobylka.pl”,
- numer strony,
- mały herb klubu.

Treść poszczególnych stron jest w pliku `SPONSORSHIP_OFFER.md`.

| Str. | Tytuł | Układ | Treść | Zdjęcia / grafiki |
|---|---|---|---|---|
| 1 | Strona tytułowa | zdjęcie na całą stronę + ciemny gradient | „Oferta sponsorska 2026/27”, podtytuł „Easy Wrap Volley Kobyłka · 2. liga kobiet · Akademia Siatkówki Volley” | zdjęcie drużyny z hali, herb klubu |
| 2 | Kim jesteśmy | 2 kolumny: tekst + zdjęcie | historia klubu (od 2021), misja, trzy filary: drużyna 2. ligi, Akademia, obozy | zdjęcie z meczu |
| 3 | Historia i wartości | oś czasu + 4 kafle wartości | 2021 – założenie klubu; kolejne sezony; wartości: Zaangażowanie, Pasja, Determinacja, Ambicja | ikony |
| 4 | Drużyna 2. ligi | pasek faktów + siatka zdjęć zawodniczek | szczebel centralny PZPS, hala w Kobyłce, miejsce w tabeli (aktualne), sztab | 6–8 zdjęć zawodniczek (wycięte, bez retuszu twarzy) |
| 5 | Akademia Siatkówki | zdjęcie + 3 kafle | dla kogo, terminy, trenerka z 2. ligi, Standardy Ochrony Małoletnich, liczba dzieci | zdjęcie z treningu (po zgodach rodziców) lub logo Akademii |
| 6 | Statystyki | 4–6 dużych liczb | liczba meczów, frekwencja, liczba zawodniczek, liczba dzieci w Akademii | infografika |
| 7 | Zasięgi w mediach | wykres słupkowy + liczby | 546 tys. FB, 322 tys. IG, 2 400+ obserwujących, 23 tys. najlepszy post; źródło i okres | zrzut posta MVP |
| 8 | Korzyści dla partnera | 6 kafli + ramka ulgi | 6 korzyści + „ulga sponsoringowa 150%” z dopiskiem o konsultacji z księgowym | ikony |
| 9 | Jak promujemy sponsorów | rysunek koszulki (przód/tył) + schemat hali z numerami 1–5 | strefy ekspozycji: przód koszulki, rękawy i plecy, spodenki, banery, rolki i grafiki | rysunek ze strony `biznes.html` |
| 10 | Przykład współpracy | case study | fortisGO MVP meczu: 14 publikacji, 37 tys. wyświetleń; zdjęcia wręczenia; cytat partnera (za zgodą) | 2–3 zdjęcia MVP |
| 11 | Pakiety | tabela 4 kolumn | Przyjaciel Akademii, Partner Klubu, Sponsor Główny, Sponsor Strategiczny; ceny „od” | – |
| 12 | Kontakt i kolejne kroki | 5 kroków + dane + kod QR | „Zostaw kontakt → 15 minut rozmowy → mecz → umowa → raport”; e-mail, adres, KRS, NIP; QR do biznes.html#kontakt-sponsor | QR |

## Przygotowanie pliku

1. Zrób plik w Canva albo w Słajdach i wyeksportuj go do PDF. Kolory i czcionki według tej listy.
2. Zapisz go w katalogu głównym repozytorium jako `oferta-sponsorska-2026-27.pdf`.
3. Dopisz w `content.py` linię `OFERTA_PDF = "oferta-sponsorska-2026-27.pdf"`.
4. Przy następnej publikacji `build.py` skopiuje plik na stronę. Przycisk „Poproś o ofertę PDF” na `biznes.html` zmieni się wtedy w „Pobierz ofertę sponsorską (PDF)”.
