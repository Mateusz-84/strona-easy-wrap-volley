# README_UPDATE – fragment do dopisania w INSTRUKCJA.md / README

## Nowe ustawienia w `content.py`

| Ustawienie | Do czego służy | Jak zmienić |
|---|---|---|
| `KORZYSCI_PARTNEROW` | 6 kart „Korzyści dla partnerów” na `biznes.html` | lista par `("Tytuł", "Opis")` |
| `PROMOCJA_SPONSOROW` | karty „Jak promujemy sponsorów” | `{"tytul", "opis", "foto": "promocja/plik.webp" albo None, "ikona"}`; zdjęcia w `img/promocja/` |
| `OPINIE_PARTNEROW` | sekcja opinii partnerów | wpis z `"zgoda": True`; bez wpisów sekcja jest ukryta |
| `ANALITYKA` | GA4 i Meta Pixel | `{"ga4": "G-…", "meta_pixel": "…"}`; `None` = wyłączone |
| `OFERTA_PDF` (opcjonalnie) | plik oferty do pobrania | plik PDF w katalogu głównym + `OFERTA_PDF = "nazwa.pdf"` |
| `PAKIETY_SPONSORSKIE` | 4 pakiety na `biznes.html` | `"cena": None` = „Wycena indywidualna”, np. `"od 2 000 zł / sezon"` po decyzji zarządu |

## Zdarzenia analityczne

Kod w `zasoby/main.js` (funkcja `zdarzenie`):

| Zdarzenie | Kiedy |
|---|---|
| `formularz_akademia` | wysłany formularz zapisu na trening próbny |
| `formularz_sponsor` | wysłany formularz dla firm |
| `klik_telefon` | kliknięty link `tel:` |
| `klik_email` | kliknięty `mailto:` albo „Skopiuj adres” |

Ręczne wywołanie z innego skryptu: `window.zdarzenieKlubu('nazwa', {parametr: 'wartość'})`.

## Dokumentacja

Folder `dokumentacja/` (pliki `.md` nie uruchamiają przebudowy strony – workflow ma `paths-ignore: "**.md"`).

## Publikacja

Bez zmian. Klub przygotowuje zmiany, a wysyłka na GitHub następuje po komendzie „zaktualizuj na stronie” (skrypt `wyslij-na-github.ps1`). GitHub Actions buduje i publikuje stronę.
