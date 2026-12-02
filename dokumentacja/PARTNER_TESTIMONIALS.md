# PARTNER_TESTIMONIALS – sekcja opinii partnerów

Sekcja jest już wdrożona na stronie `biznes.html`. Na razie jest **ukryta**, bo na stronie publikujemy tylko prawdziwe opinie podpisane przez partnerów i opublikowane za ich zgodą. Pojawi się sama, gdy w `content.py` zostanie wpisana pierwsza opinia z `"zgoda": True`.

## Miejsce na stronie

`biznes.html`, po sekcji „Pakiety sponsorskie”, a przed „Jak zaczynamy”. Firma widzi opinie, zanim zdecyduje o kontakcie.

## Układ

- Nagłówek: **Co mówią nasi partnerzy**.
- Do 3 kart w rzędzie na komputerze (siatka `auto-fit, min 260 px`), na telefonie jedna pod drugą.
- Karta:
  - cytat (18 px),
  - żółty pasek po lewej stronie,
  - podpis: imię i nazwisko, rola, firma.
- Pod kartami przycisk **„Dołącz do partnerów klubu”** → formularz `#kontakt-sponsor`.

## Wygląd

- tło karty: jasnoszare `var(--tlo)`, zaokrąglenie 20 px,
- akcent: lewy pasek 5 px w kolorze `#FFC72C`,
- cytat: kolor `#001A3F`, podpis szary `#4A5A70`, imię i nazwisko granatowe, pogrubione,
- kod: `build.py → opinie_partnerow_html()`, style `.bz-opinie`, `.bz-opinia` w `zasoby/style.css`.

## Jak dodać opinię

W `content.py`:

```python
OPINIE_PARTNEROW = [
    {"cytat": "Treść opinii – 1–3 zdania, konkretnie.",
     "osoba": "Imię Nazwisko", "rola": "właściciel", "firma": "Nazwa firmy", "zgoda": True},
]
```

Następnie komenda „zaktualizuj na stronie”.

## Jak zebrać opinie (procedura)

1. Po 2–3 meczach z ekspozycją wyślij partnerowi raport (liczba publikacji, wyświetlenia, zdjęcia).
2. W tej samej wiadomości poproś o 2–3 zdania opinii. Gotowy tekst:

> Dzień dobry, dziękujemy za wsparcie drużyny w tym sezonie. W załączniku przesyłamy krótki raport z ekspozycji Państwa marki. Czy moglibyśmy opublikować na stronie klubu 2–3 zdania o tym, jak oceniają Państwo współpracę? Podpiszemy opinię imieniem, nazwiskiem i nazwą firmy – tylko za Państwa zgodą. Pozdrawiamy, Zarząd Klubu Sportowego Volley

3. Zgodę zapisz w mailu (wystarczy odpowiedź „zgadzam się na publikację”).
4. Wpisz opinię do `content.py`.

## Pytania pomocnicze dla partnera

- Dlaczego zdecydowali się Państwo wspierać klub?
- Co z ekspozycji (koszulki, MVP, social media, hala) okazało się najbardziej wartościowe?
- Czy klienci lub pracownicy zauważyli współpracę?
- Czy polecił(a)by Pan/Pani współpracę innym firmom?

## Zasady

- Bez wymyślonych ani „poprawionych” opinii – tylko słowa partnera, najwyżej skrócone za jego akceptacją.
- Nie więcej niż 3 opinie na raz; najlepiej od różnych branż i pakietów.
- Opinie odświeżać co sezon.
