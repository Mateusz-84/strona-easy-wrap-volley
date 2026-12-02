# SEO_STRATEGY – volleykobylka.pl

## 1. Cele

| Cel | Wskaźnik | Termin |
|---|---|---|
| Akademia w top 3 Google na „siatkówka dla dzieci [miasto]” dla Kobyłki, Wołomina, Radzymina, Marek, Zielonki | pozycja w Google Search Console | 6 miesięcy |
| Więcej zapisów z Google | zdarzenie `formularz_akademia` ze źródła google / organic (GA4) | od wdrożenia GA4 |
| Firmy znajdują ofertę | wejścia na `biznes.html` z Google + `formularz_sponsor` | 12 miesięcy |
| Profil w Mapach Google | 15+ opinii, posty co tydzień | 90 dni |

## 2. Strategia w trzech filarach

1. **SEO lokalne (Akademia).** Strony lokalne dla 5 miast są wdrożone. Kolejne: Ząbki, Warszawa-Białołęka, Tłuszcz/Klembów. Każda ma unikalne FAQ, czas dojazdu i nazwy osiedli. Ważny jest też Profil Firmy w Google: opinie, zdjęcia, posty, obszar obsługi.
2. **Treści (blog).** Dwa wpisy miesięcznie. Każdy wpis linkuje do jednej strony konwersji (`akademia.html#zapisy` albo `biznes.html#kontakt-sponsor`) i jednej strony lokalnej.
3. **Autorytet (linki).** Szkoły (zajęcia pozalekcyjne), Urząd Miasta Kobyłka, portale powiatu wołomińskiego, strony sponsorów („wspieramy Volley Kobyłka” z linkiem), PZPS/MWZPS (profil klubu).

## 3. Słowa kluczowe

### Akademia (intencja: zapis)
| Fraza | Strona docelowa |
|---|---|
| siatkówka dla dzieci Kobyłka | akademia.html |
| siatkówka dla dzieci Wołomin | siatkowka-dla-dzieci-wolomin.html |
| siatkówka dla dzieci Radzymin | siatkowka-dla-dzieci-radzymin.html |
| siatkówka dla dzieci Marki | siatkowka-dla-dzieci-marki.html |
| siatkówka dla dzieci Zielonka | siatkowka-dla-dzieci-zielonka.html |
| siatkówka dla dziewczynek Kobyłka | akademia.html |
| zajęcia sportowe dla dzieci Kobyłka | akademia.html |
| zajęcia dodatkowe dla dzieci Wołomin | strona Wołomin |
| minisiatkówka Wołomin | strona Wołomin |
| treningi siatkówki dla dzieci Ząbki | nowa strona Ząbki |
| siatkówka dla dzieci Białołęka | nowa strona Białołęka |

### Drużyna (intencja: kibic, informacja)
| Fraza | Strona |
|---|---|
| siatkówka kobiet Kobyłka | easy-wrap-volley.html |
| Easy Wrap Volley Kobyłka | easy-wrap-volley.html |
| 2 liga kobiet siatkówka grupa 2 | terminarz.html |
| mecze siatkówki Kobyłka | terminarz.html |
| klub siatkarski Kobyłka | strona drużyny |

### Firmy (intencja: współpraca)
| Fraza | Strona |
|---|---|
| sponsoring siatkówki Kobyłka | biznes.html |
| sponsoring sportu Wołomin | biznes.html |
| reklama na koszulkach sportowych | biznes.html |
| ulga sponsoringowa sport klub | wpis blogowy → biznes.html |

Wolumeny fraz trzeba sprawdzić w Planerze słów kluczowych Google Ads. Dla fraz lokalnych są małe, ale intencja zapisu jest bardzo wysoka.

## 4. Struktura bloga

Obecnie są poradniki Akademii (`poradniki.py` → `akademia-poradnik/...`). Proponowana struktura:

```
/akademia-poradnik/        ← Akademia: rodzice (istnieje)
   /akademia-poradnik/<temat>.html
/blog/                     ← nowe: drużyna, klub, firmy
   /blog/druzyna/<temat>.html
   /blog/dla-firm/<temat>.html
```

**Szablon wpisu:**
- H1 z frazą,
- odpowiedź w 2 zdaniach na górze,
- 600–1200 słów,
- 1–2 zdjęcia z opisem `alt`,
- FAQ (2–3 pytania, dane strukturalne FAQPage),
- box CTA,
- 2 linki wewnętrzne,
- data aktualizacji.

**Zasady:**
- Wpisy nie są podpisywane imieniem i nazwiskiem – autor: „Akademia Siatkówki Volley” albo „Volley Kobyłka”.
- Wpis trafia do mapy strony, do IndexNow i do posta na Facebooku z linkiem z UTM.

## 5. 30 tematów artykułów

### Akademia – decyzja o zapisie
1. Od ilu lat siatkówka? Najlepszy wiek na start
2. Siatkówka czy piłka nożna dla dziewczynki – porównanie
3. Jakie zajęcia sportowe wybrać dla córki w klasie 3
4. Siatkówka a nieśmiałe dziecko – jak sport buduje pewność siebie
5. Czy siatkówka jest bezpieczna dla dzieci? Kontuzje i profilaktyka
6. Jak przekonać dziecko do sportu, gdy woli telefon
7. Ile treningów tygodniowo dla 9-latki
8. Minisiatkówka – co to jest i jak wyglądają turnieje
9. Jak pogodzić treningi siatkówki ze szkołą
10. Standardy Ochrony Małoletnich – o co pytać klub przed zapisem

### Akademia – praktyka
11. Co spakować na trening siatkówki – lista
12. Nakolanniki dla dziecka – kiedy są potrzebne
13. Co jeść przed treningiem po szkole
14. 5 zabaw z piłką w domu dla młodej siatkarki
15. Dojazd na trening z Wołomina, Radzymina i Zielonki
16. Jak mądrze kibicować dziecku
17. Pierwszy turniej dziecka – jak się przygotować
18. Wakacje bez sportu? Jak utrzymać formę latem

### Drużyna i klub
19. Zasady siatkówki w 5 minut – dla rodziców i nowych kibiców
20. Pozycje w siatkówce – kim może zostać Twoja córka
21. Jak zaczynały nasze zawodniczki – seria wywiadów
22. Dzień z życia zawodniczki 2. ligi
23. 2. liga kobiet – jak działają rozgrywki, w których gramy
24. Podsumowanie rundy – wyniki i najlepsze akcje
25. Jak zostać wolontariuszem klubu

### Dla firm
26. Dlaczego warto sponsorować lokalny klub sportowy
27. Ulga sponsoringowa 150% – jak działa przy wspieraniu klubu sportowego (do konsultacji z księgowym)
28. Ile kosztuje sponsoring sportu lokalnego – przykłady
29. Case study: nagroda MVP meczu – 14 publikacji i 37 tys. wyświetleń
30. Firmy z powiatu wołomińskiego, które wspierają sport

## 6. SEO techniczne – lista kontrolna

| Element | Stan |
|---|---|
| Unikalne title i description | ✓ |
| Dane strukturalne: SportsTeam, SportsClub, SportsEvent, FAQPage, BreadcrumbList | ✓ |
| Mapa strony + IndexNow | ✓ |
| Kanoniczne adresy, przekierowanie `sponsorzy.html` → `biznes.html` | ✓ |
| Opisy alt wszystkich zdjęć | ✓ (0 braków) |
| Kontrast WCAG AA | ✓ po tej wersji |
| Kompresja/cache na hostingu | sprawdzić na serwerze (lokalny test bez kompresji) |
| Warianty `srcset` dla dużych zdjęć | do zrobienia |
| Dłuższe profile zawodniczek | do zrobienia |

## 7. Rytm pracy

- **Co tydzień:** post w Profilu Firmy w Google, 2 rolki z linkiem z UTM.
- **Co 2 tygodnie:** wpis na blogu, przegląd Search Console (nowe zapytania, strony niezaindeksowane → prośba o indeksowanie).
- **Co miesiąc:** raport GA4 (konwersje według źródeł), nowe opinie w Google.
