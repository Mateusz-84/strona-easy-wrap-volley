# Release notes – volleykobylka.pl, grudzień 2026

## Co nowego dla firm

Strona **2. Liga & Sponsoring** (`biznes.html`) prowadzi firmę krok po kroku:

1. Dlaczego Volley Kobyłka
2. Nasze liczby
3. Korzyści dla partnerów
4. Jak promujemy sponsorów
5. Gdzie pojawi się Twoja firma
6. Pakiety
7. Jak zaczynamy
8. Nasi partnerzy
9. Kontakt

Sekcja „Jak promujemy sponsorów” pokazuje prawdziwe zdjęcia: stroje, grafikę meczową i wręczenie nagrody MVP. Formularz zbiera komplet danych do wysłania oferty.

## Co nowego w pomiarze

Strona jest gotowa na Google Analytics 4 i Piksel Meta. Wystarczy wpisać identyfikatory w `content.py`. Pomiar obejmuje cztery konwersje: zapis do Akademii, zapytanie sponsora, kliknięcie telefonu i kliknięcie e-maila. Skrypty ładują się dopiero po zgodzie odwiedzającego.

## Dostępność

Strona spełnia wymagania kontrastu WCAG 2 AA. axe-core nie zgłasza błędów na 4 głównych stronach, a Lighthouse Accessibility wynosi 100 na stronie głównej, w Akademii i na stronie dla firm.

## Bez zmian

- Strona główna: tylko dwa kafle wyboru (decyzja klubu).
- Formularz Akademii: pola ustalone 1 grudnia.
- Adresy stron. Stary adres `sponsorzy.html` dalej przekierowuje na nowy.

## Do zrobienia po stronie klubu

1. Ceny pakietów → `content.py`.
2. Oferta PDF wg `SPONSORSHIP_OFFER_PDF_STRUCTURE.md`.
3. Identyfikatory GA4 i Meta Pixel + uzupełnienie polityki prywatności.
4. Opinie partnerów za zgodą.
5. Zdjęcia z treningu Akademii po zebraniu zgód rodziców.
