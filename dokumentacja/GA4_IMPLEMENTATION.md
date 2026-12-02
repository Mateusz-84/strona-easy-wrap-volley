# GA4_IMPLEMENTATION – Google Analytics 4 na volleykobylka.pl

## Stan wdrożenia

Kod jest gotowy i czeka na identyfikator pomiaru. Dopóki `content.py → ANALITYKA["ga4"]` ma wartość `None`, strona nie ładuje Google Analytics i nie pokazuje banera cookies.

| Element | Gdzie w kodzie | Stan |
|---|---|---|
| Konfiguracja identyfikatora | `content.py → ANALITYKA` | czeka na `G-…` |
| Wstawienie konfiguracji do `<head>` | `szablony.py → analityka_konfig()` | gotowe |
| Baner zgody (Akceptuję / Tylko niezbędne) | `zasoby/main.js → analityka()`, styl `.zgoda` | gotowe |
| Ładowanie `gtag.js` dopiero po zgodzie | `zasoby/main.js → laduj()` | gotowe |
| Zdarzenia konwersji | `zasoby/main.js → zdarzenie()` | gotowe, testy przeszły |

## 1. Instalacja (jednorazowo, ok. 15 minut)

1. Wejdź na analytics.google.com, utwórz konto **Volley Kobyłka** i usługę **volleykobylka.pl** (strefa czasowa Polska, waluta PLN).
2. Dodaj strumień danych „Sieć”: adres `https://volleykobylka.pl`, nazwa „Strona klubu”.
3. Skopiuj identyfikator pomiaru (`G-XXXXXXXXXX`).
4. W `content.py` wpisz:
   ```python
   ANALITYKA = {"ga4": "G-XXXXXXXXXX", "meta_pixel": None}
   ```
5. Uzupełnij politykę prywatności (sekcja o plikach cookie: Google Analytics, cel – statystyka, czas przechowywania 14 miesięcy).
6. Wydaj komendę „zaktualizuj na stronie”.

## 2. Konfiguracja w panelu GA4

- **Administracja → Przechowywanie danych:** 14 miesięcy.
- **Administracja → Strumienie danych → Pomiar zaawansowany:** włączone przewijanie, kliknięcia wychodzące, interakcje z formularzami.
- **Administracja → Ruch wewnętrzny:** oznacz IP klubu i trenerów (żeby nie liczyć własnych wejść).
- **Połącz z Google Search Console** (usługa `https://volleykobylka.pl/` jest już zweryfikowana) – raporty zapytań z Google.

## 3. Zdarzenia wysyłane przez stronę

| Zdarzenie | Kiedy | Parametry |
|---|---|---|
| `formularz_akademia` | po potwierdzeniu wysyłki formularza Akademii (FormSubmit zwrócił sukces) | `strona` |
| `formularz_sponsor` | po potwierdzeniu wysyłki formularza dla firm na `biznes.html` | `strona` |
| `klik_telefon` | kliknięcie dowolnego linku `tel:` | `strona`, `cel` (numer) |
| `klik_email` | kliknięcie linku `mailto:` albo przycisku „Skopiuj adres” | `strona`, `cel` (adres lub `kopiuj-adres`) |

Zdarzenia trafiają zawsze do `window.dataLayer`, co pozwala później dołożyć Google Tag Managera bez zmian w kodzie. Do GA4 trafiają tylko po zgodzie.

## 4. Konwersje (zdarzenia kluczowe)

W GA4: **Administracja → Zdarzenia → oznacz jako zdarzenie kluczowe**:

| Zdarzenie | Znaczenie biznesowe | Wartość umowna (opcjonalnie) |
|---|---|---|
| `formularz_akademia` | zgłoszenie na trening próbny | 50 zł |
| `formularz_sponsor` | lead sponsorski | 300 zł |
| `klik_telefon` | kontakt telefoniczny | 20 zł |
| `klik_email` | kontakt mailowy | 20 zł |

Wartości umowne pozwalają porównać kanały (Facebook, Google, plakaty). Klub może je zmienić.

## 5. Raporty do sprawdzania co miesiąc

1. **Pozyskiwanie → Pozyskiwanie ruchu:** źródła wejść (google / organic, facebook / social, l.facebook.com).
2. **Zaangażowanie → Zdarzenia:** liczba czterech konwersji.
3. **Eksploracja „Ścieżka”:** `akademia.html` → `formularz_akademia`. Wskaźnik: odsetek wejść zakończonych zapisem.
4. **Eksploracja „Swobodna”:** wymiar „Strona docelowa”, dane „Zdarzenia kluczowe” – które strony lokalne (Wołomin, Radzymin…) przynoszą zapisy.
5. **Porównanie z formularzem:** pole „Skąd wiesz o Akademii?” w mailach FormSubmit. GA4 nie widzi poleceń ustnych, a formularz je zapisuje.

## 6. Oznaczanie linków (UTM)

Linki w postach i reklamach zawsze z UTM, np.:

```
https://volleykobylka.pl/akademia.html?utm_source=facebook&utm_medium=social&utm_campaign=nabor-2027#zapisy
https://volleykobylka.pl/biznes.html?utm_source=email&utm_medium=outreach&utm_campaign=sponsorzy-2027
https://volleykobylka.pl/akademia.html?utm_source=plakat&utm_medium=offline&utm_campaign=szkoly-2027#zapisy
```

## 7. Test po wdrożeniu

1. Otwórz stronę w trybie incognito i kliknij „Akceptuję”.
2. W GA4: **Raporty → Czas rzeczywisty**. Wejście powinno być widoczne.
3. Kliknij numer telefonu. W czasie rzeczywistym pojawi się `klik_telefon`.
4. Wyślij testowe zgłoszenie (np. „TEST – nie oddzwaniać”). Pojawi się `formularz_akademia`.
