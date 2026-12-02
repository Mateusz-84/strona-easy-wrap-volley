# META_PIXEL_IMPLEMENTATION – Piksel Meta (Facebook, Instagram)

## Stan wdrożenia

Kod jest gotowy i czeka na identyfikator piksela. Ładuje się tylko po kliknięciu „Akceptuję” w banerze zgody, tym samym co dla GA4.

| Element | Gdzie | Stan |
|---|---|---|
| Identyfikator | `content.py → ANALITYKA["meta_pixel"]` | czeka na numer |
| Ładowanie `fbevents.js` + `PageView` po zgodzie | `zasoby/main.js → laduj()` | gotowe |
| Zdarzenia standardowe `Lead` i `Contact` | `zasoby/main.js → zdarzenie()` | gotowe |

## 1. Instalacja

1. W Meta Business Suite (portfolio firmowe klubu) wejdź w **Menedżer zdarzeń → Połącz źródła danych → Sieć → Piksel Meta**.
2. Nazwa: „volleykobylka.pl”. Skopiuj identyfikator piksela (15–16 cyfr).
3. W `content.py` wpisz:
   ```python
   ANALITYKA = {"ga4": "G-…", "meta_pixel": "123456789012345"}
   ```
4. W polityce prywatności dopisz Meta Platforms (cel: mierzenie skuteczności reklam i remarketing).
5. W Menedżerze zdarzeń: **Ustawienia → Domeny** – dodaj i zweryfikuj `volleykobylka.pl` (rekord DNS TXT u Simply.com lub plik HTML w folderze strony).
6. Wydaj komendę „zaktualizuj na stronie”.

## 2. Zdarzenia

| Zdarzenie Meta | Kiedy | Odpowiednik GA4 |
|---|---|---|
| `PageView` | każde wejście po zgodzie | page_view |
| `Lead` (`content_name: formularz_akademia`) | wysłany formularz Akademii | `formularz_akademia` |
| `Lead` (`content_name: formularz_sponsor`) | wysłany formularz dla firm | `formularz_sponsor` |
| `Contact` (`content_name: klik_telefon`) | kliknięcie telefonu | `klik_telefon` |
| `Contact` (`content_name: klik_email`) | kliknięcie lub skopiowanie e-maila | `klik_email` |

W Menedżerze zdarzeń utwórz **konwersje niestandardowe**:
- „Zapis Akademia”: `Lead` z `content_name = formularz_akademia`,
- „Lead sponsor”: `Lead` z `content_name = formularz_sponsor`.

## 3. Grupy odbiorców (Menedżer reklam → Grupy odbiorców)

| Nazwa | Reguła | Do czego |
|---|---|---|
| R-Akademia-30 | odwiedzili adresy zawierające `akademia` lub `siatkowka-dla-dzieci` w ostatnich 30 dniach | remarketing zapisu |
| R-Akademia-bez-zapisu | jak wyżej, z wykluczeniem `Lead / formularz_akademia` | najważniejsza grupa remarketingowa |
| R-Biznes-60 | odwiedzili `biznes.html` w ostatnich 60 dniach, bez `formularz_sponsor` | remarketing do firm |
| Z-Akademia | wysłali formularz Akademii (180 dni) | wykluczenie z reklam naboru |
| E-Interakcje | osoby, które w ostatnich 365 dniach wchodziły w interakcję z profilami FB/IG klubu | rozszerzenie zasięgu |
| LAL-Zapisy 1% | podobni do „Z-Akademia”, Polska, gdy grupa przekroczy 100 osób | pozyskanie nowych rodziców |

**Ograniczenia lokalne:** reklamy Akademii kierujemy do dorosłych (rodziców) w promieniu 15 km od Kobyłki. Nigdy nie kierujemy ich do dzieci.

## 4. Remarketing – schemat kampanii

| Kampania | Grupa | Kreacja | Cel |
|---|---|---|---|
| Nabór – zimno | rodzice 30–50 lat, 15 km | rolka z treningu „Twoja córka nigdy nie grała? Świetnie.” | ruch na `akademia.html#zapisy` |
| Nabór – remarketing | R-Akademia-bez-zapisu | zdjęcie trenerki + „Pierwszy trening bezpłatny, bez zobowiązań” | konwersja „Zapis Akademia” |
| Firmy – remarketing | R-Biznes-60 | grafika „Ulga sponsoringowa 150%” + zdjęcie MVP | konwersja „Lead sponsor” |

Budżet testowy (propozycja): 10–20 zł dziennie na kampanię przez 14 dni, potem przesunięcie budżetu do kampanii z najniższym kosztem konwersji.

## 5. Test

1. Zainstaluj w Chrome rozszerzenie Meta Pixel Helper.
2. Wejdź na stronę i kliknij „Akceptuję”. Pixel Helper pokaże `PageView`.
3. Kliknij telefon – pojawi się `Contact`.
4. W Menedżerze zdarzeń użyj zakładki **Testuj zdarzenia** i wyślij testowe zgłoszenie – pojawi się `Lead`.
