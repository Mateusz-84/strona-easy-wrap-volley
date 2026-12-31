# =====================================================================
#  SZABLONY.PY – WYGLĄD ELEMENTÓW STRONY (HTML)
# ---------------------------------------------------------------------
#  Tu są „klocki”, z których build.py składa podstrony:
#  układ strony (nagłówek, menu, stopka), karta meczu, karta zawodniczki,
#  tabela, plakat meczu itd.
#  Treści NIE wpisuje się tutaj – tylko w content.py.
#
#  Zmienna p = „prefiks ścieżki”: "" dla stron w folderze głównym,
#  "../" dla stron w podfolderach (np. aktualnosci/). Dzięki temu
#  linki do CSS, zdjęć i innych stron działają z każdego miejsca.
# =====================================================================

import json
import re
import os
from datetime import date, datetime, timedelta, timezone
from html import escape

import content as C

FOLDER = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------------
# Polskie nazwy dni i miesięcy
# ---------------------------------------------------------------------
DNI_KROTKO = ["Pon", "Wt", "Śr", "Czw", "Pt", "Sob", "Nie"]
DNI = ["Poniedziałek", "Wtorek", "Środa", "Czwartek", "Piątek", "Sobota", "Niedziela"]
MIES_KROTKO = ["Sty", "Lut", "Mar", "Kwi", "Maj", "Cze", "Lip", "Sie", "Wrz", "Paź", "Lis", "Gru"]
MIESIACE = ["Styczeń", "Luty", "Marzec", "Kwiecień", "Maj", "Czerwiec",
            "Lipiec", "Sierpień", "Wrzesień", "Październik", "Listopad", "Grudzień"]
MIESIACE_DOP = ["stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca",
                "lipca", "sierpnia", "września", "października", "listopada", "grudnia"]

# Menu główne: (plik, nazwa, na_komputerze)
#   na_komputerze=False → pozycja jest tylko w menu na telefonie i w stopce,
#   żeby menu na komputerze miało 6 najważniejszych pozycji.
#   Galeria i Sklep pokazują się dopiero, gdy mają treść (zdjęcia / produkty).
# volleykobylka.pl (index.html) to strona wyboru: drużyna albo Akademia.
# Część drużyny zaczyna się od START_DRUZYNY, Akademia ma własną stronę akademia.html.
START_DRUZYNY = "easy-wrap-volley.html"
MENU = [
    (START_DRUZYNY, "Strona drużyny", False),
    ("aktualnosci.html", "Aktualności", True),
    ("druzyny.html", "Drużyny", True),
    ("terminarz.html", "Terminarz", True),
    ("galeria.html", "Galeria", False),
    ("sklep.html", "Sklep", False),
    ("biznes.html", "Dla firm", True),
    ("o-klubie.html", "O klubie", False),
    ("kontakt.html", "Kontakt", True),
]


# Ikony serwisów społecznościowych (proste znaki SVG w kolorze tekstu – currentColor)
IKONY_SOCIAL = {
    "facebook": ("Facebook", '<path fill="currentColor" d="M13.5 22v-8h2.7l.4-3.2h-3.1V8.8c0-.9.3-1.6 1.6-1.6h1.7V4.4c-.3 0-1.3-.1-2.5-.1-2.5 0-4.1 1.5-4.1 4.2v2.3H7.5V14h2.7v8z"/>'),
    "instagram": ("Instagram", '<rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/>'
                               '<circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="2"/>'
                               '<circle cx="17.3" cy="6.7" r="1.3" fill="currentColor"/>'),
    "youtube": ("YouTube", '<path fill="currentColor" fill-rule="evenodd" d="M6 5h12a4 4 0 0 1 4 4v6a4 4 0 0 1-4 4H6a4 4 0 0 1-4-4V9a4 4 0 0 1 4-4zm4 3.8v6.4l5.6-3.2z"/>'),
}


def social_linki(klasa, z_lista=False, zrodlo=None, kto="klubu"):
    """Ikony Facebook / Instagram / YouTube z linkami do profili (domyślnie drużyny – C.KLUB)."""
    zrodlo = zrodlo or C.KLUB
    linki = []
    for klucz, (nazwa, ksztalt) in IKONY_SOCIAL.items():
        adres = zrodlo.get(klucz)
        if not adres:
            continue
        a = (f'<a class="ikona-social" href="{e(adres)}" target="_blank" rel="noopener" '
             f'aria-label="{nazwa} – profil {kto}" title="{nazwa}">'
             f'<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true">{ksztalt}</svg></a>')
        linki.append(f"<li>{a}</li>" if z_lista else a)
    return "".join(linki)


def galeria_ma_zdjecia():
    for a in C.GALERIA:
        folder = os.path.join(FOLDER, "img", "galeria", a["folder"])
        if os.path.isdir(folder) and any(f.lower().endswith((".webp", ".jpg", ".jpeg", ".png")) for f in os.listdir(folder)):
            return True
    return False


def sklep_ma_produkty():
    return bool(C.SKLEP.get("produkty"))


def menu_pozycje():
    """Pozycje menu bez pustych działów (Galeria bez zdjęć, Sklep bez produktów)."""
    ukryte = set()
    if not galeria_ma_zdjecia():
        ukryte.add("galeria.html")
    if not sklep_ma_produkty():
        ukryte.add("sklep.html")
    return [m for m in MENU if m[0] not in ukryte]


def e(tekst):
    """Bezpieczne wstawienie tekstu do HTML (zamienia < > & " na encje)."""
    return escape(str(tekst)) if tekst is not None else ""


def data_pl(d, z_rokiem=True):
    """2026-10-24 → „24 października 2026”."""
    return f"{d.day} {MIESIACE_DOP[d.month - 1]}" + (f" {d.year}" if z_rokiem else "")


def przesuniecie_pl(d):
    """Polska strefa czasu: +02:00 latem (od ostatniej niedzieli marca do ostatniej niedzieli października)."""
    def ostatnia_niedziela(rok, miesiac):
        dzien = date(rok, miesiac, 31)
        return dzien - timedelta(days=(dzien.weekday() + 1) % 7)
    lato = ostatnia_niedziela(d.year, 3) <= d < ostatnia_niedziela(d.year, 10)
    return 2 if lato else 1


def iso_pl(d, godzina):
    """Data i godzina w formacie, który rozumie JavaScript, z polską strefą czasu."""
    g = godzina or "12:00"
    return f"{d.isoformat()}T{g}:00+0{przesuniecie_pl(d)}:00"


# ---------------------------------------------------------------------
# Zdjęcia i herby
# ---------------------------------------------------------------------
def jest_plik(sciezka):
    return bool(sciezka) and os.path.isfile(os.path.join(FOLDER, "img", sciezka))


_WERSJE = {}


def wersja_pliku(sciezka):
    """Krótki skrót zawartości pliku z img/ – dopisywany do adresu (?v=…), żeby po podmianie zdjęcia
    przeglądarki i serwer od razu pokazały nowe, a nie stare z pamięci podręcznej."""
    if sciezka not in _WERSJE:
        import hashlib
        try:
            with open(os.path.join(FOLDER, "img", sciezka), "rb") as f:
                _WERSJE[sciezka] = hashlib.md5(f.read()).hexdigest()[:8]
        except OSError:
            _WERSJE[sciezka] = ""
    return _WERSJE[sciezka]


def src_img(p, sciezka):
    v = wersja_pliku(sciezka)
    return f"{p}img/{sciezka}" + (f"?v={v}" if v else "")


# Mniejsze wersje zdjęć (srcset): przeglądarka pobiera rozmiar pasujący do miejsca na ekranie.
#   Tylko zmniejszanie (bez poprawiania twarzy). Pliki powstają przy budowaniu w strona/img/_w<szer>/…
#   Bez biblioteki Pillow strona buduje się jak dawniej – bez srcset.
_SZEROKOSCI = (120, 240, 360, 480, 640)
_ROZMIARY = {}
WARIANTY = set()        # (ścieżka, szerokość) do wygenerowania po skopiowaniu img/


def _szerokosc(sciezka):
    if sciezka not in _ROZMIARY:
        try:
            from PIL import Image
            with Image.open(os.path.join(FOLDER, "img", sciezka)) as im:
                _ROZMIARY[sciezka] = im.width
        except Exception:
            _ROZMIARY[sciezka] = 0
    return _ROZMIARY[sciezka]


def srcset(p, sciezka, sizes):
    """' srcset=… sizes=…' dla zdjęcia z img/ albo pusty tekst (brak Pillow, za mały plik, SVG)."""
    if not sizes or not jest_plik(sciezka) or not sciezka.lower().endswith((".webp", ".jpg", ".jpeg", ".png")):
        return ""
    w = _szerokosc(sciezka)
    mniejsze = [x for x in _SZEROKOSCI if x < w * 0.85]
    if not w or not mniejsze:
        return ""
    v = wersja_pliku(sciezka)
    sufiks = f"?v={v}" if v else ""
    czesci = []
    for x in mniejsze:
        WARIANTY.add((sciezka, x))
        czesci.append(f"{p}img/_w{x}/{sciezka}{sufiks} {x}w")
    czesci.append(f"{src_img(p, sciezka)} {w}w")
    return f' srcset="{e(", ".join(czesci))}" sizes="{e(sizes)}"'


def generuj_warianty(wyjscie):
    """Po skopiowaniu img/ do strony: zapisz mniejsze wersje zdjęć użytych z srcset."""
    try:
        from PIL import Image
    except ImportError:
        return 0
    ile = 0
    for sciezka, x in sorted(WARIANTY):
        cel = os.path.join(wyjscie, "img", f"_w{x}", sciezka)
        if os.path.isfile(cel):
            continue
        try:
            with Image.open(os.path.join(FOLDER, "img", sciezka)) as im:
                h = round(im.height * x / im.width)
                mala = im.convert("RGBA" if im.mode in ("RGBA", "LA", "P") else "RGB").resize((x, h), Image.LANCZOS)
                os.makedirs(os.path.dirname(cel), exist_ok=True)
                mala.save(cel, "WEBP", quality=82, method=6)
                ile += 1
        except Exception as blad:
            print("  Uwaga: nie udało się zmniejszyć", sciezka, blad)
    return ile


def img(p, sciezka, alt, klasa="", lazy=True, sizes=None):
    """Znacznik <img> albo pusty tekst, gdy pliku nie ma (wtedy CSS pokaże grafikę zastępczą).
    sizes – szerokość na ekranie (np. "(max-width: 599px) 60vw, 290px"): dodaje mniejsze wersje zdjęcia."""
    if not jest_plik(sciezka):
        return ""
    ladowanie = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return f'<img class="{klasa}" src="{e(src_img(p, sciezka))}"{srcset(p, sciezka, sizes)} alt="{e(alt)}"{ladowanie}>'


def inicjaly(nazwa):
    slowa = [s for s in str(nazwa).replace(".", " ").split() if s]
    if not slowa:
        return "?"
    if slowa[0].isupper() and 2 <= len(slowa[0]) <= 4:
        return slowa[0]
    return "".join(s[0] for s in slowa[:2]).upper()


def skrot_hali(nazwa):
    """Związek podaje czasem kilka hal w jednym polu („hala A ; Hala dodatkowa: …”) – zostaw pierwszą."""
    if not nazwa:
        return ""
    n = nazwa.split(";")[0].strip()
    n = n.replace("Hala Sportowa przy", "Hala przy").replace("hala sportowa przy", "hala przy")
    return n[:1].upper() + n[1:]


LICZNIK_ZAPAS = 0      # ostatnia znana liczba odwiedzin – ustawia build.py (dane/licznik.json)


LICZNIK_MIESIAC = ""    # „RRRRMM” miesiąca, z którego pochodzi LICZNIK_ZAPAS – ustawia build.py
LICZNIK_DZIENNIK = {}


def licznik_html():
    """Licznik wejść w stopce – od zera każdego miesiąca. Liczbę odświeża main.js; do tego czasu (albo gdy
    serwis liczników nie odpowiada) widać ostatnią znaną liczbę z bieżącego miesiąca."""
    L = getattr(C, "LICZNIK", {}) or {}
    if not L.get("wlaczony"):
        return ""
    zapas = LICZNIK_ZAPAS
    mies = LICZNIK_MIESIAC
    nazwa = ""
    if mies:
        nazwa = ["styczniu", "lutym", "marcu", "kwietniu", "maju", "czerwcu", "lipcu", "sierpniu", "wrześniu",
                 "październiku", "listopadzie", "grudniu"][int(mies[4:]) - 1]
    return (f'<span class="licznik-wysw" data-cichy data-wyswietlenia="{e(L["przestrzen"])}/{e(L["klucz"])}" data-zapas-mies="{e(mies)}"'
            f'{f" data-zapas={zapas}" if zapas else ""} hidden title="Wejścia na stronę w tym miesiącu">'
            f'<svg viewBox="0 0 24 24" width="13" height="13" aria-hidden="true"><path fill="currentColor" '
            f'd="M12 5C6.5 5 2.7 9.3 1.5 12c1.2 2.7 5 7 10.5 7s9.3-4.3 10.5-7C21.3 9.3 17.5 5 12 5zm0 11a4 4 0 1 1 0-8 4 4 0 0 1 0 8zm0-6a2 2 0 1 0 0 4 2 2 0 0 0 0-4z"/></svg>'
            # licznik jest „cichy” (liczy tylko do statystyk) – bez tekstu w HTML, żeby Google i czytniki go nie widziały
            f'<span data-wyswietlenia-liczba></span><span class="licznik-wysw__mies" data-wyswietlenia-mies></span></span>')


WSTEP_WOLNY_HTML = ('<span class="hero__wstep"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" '
    'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M3 8.5V6.8C3 6.4 3.4 6 3.8 6h16.4c.4 0 .8.4.8.8v1.7a3.5 3.5 0 0 0 0 7v1.7c0 .4-.4.8-.8.8H3.8c-.4 0-.8-.4-.8-.8v-1.7a3.5 3.5 0 0 0 0-7z"/>'
    '<path d="M15 6.5v2M15 11v2M15 15.5v2"/></svg>Wstęp wolny</span>')


def herb_svg(tekst, kolor, klasa="herb"):
    rozmiar = 22 if len(tekst) <= 2 else 18 if len(tekst) == 3 else 14
    return (f'<svg class="{klasa}" viewBox="0 0 60 70" aria-hidden="true">'
            f'<path d="M30 2 56 10v24c0 17-11 28-26 34C15 62 4 51 4 34V10Z" fill="{e(kolor)}" stroke="#fff" stroke-width="3"/>'
            f'<text x="30" y="42" text-anchor="middle" font-family="Bebas Neue,Impact,sans-serif" '
            f'font-size="{rozmiar}" fill="#fff">{e(tekst)}</text></svg>')


def herb_nasz_svg(klasa="herb"):
    """Zastępczy herb klubu – podmień plik w img/herby/, a zniknie."""
    return (f'<svg class="{klasa}" viewBox="0 0 60 70" aria-hidden="true">'
            '<path d="M30 2 56 10v24c0 17-11 28-26 34C15 62 4 51 4 34V10Z" fill="#002F6C" stroke="#fff" stroke-width="3"/>'
            '<path d="M4 40 56 22v8L4 48Z" fill="#FFC72C"/>'
            '<path d="M30 6 33 22 27 30 32 44 28 66" fill="none" stroke="#069DDF" stroke-width="2.5"/>'
            '<text x="30" y="34" text-anchor="middle" font-family="Bebas Neue,Impact,sans-serif" font-size="18" fill="#fff">EWV</text></svg>')


def herb(p, druzyna, klasa="herb"):
    """Herb drużyny: nasz, rywala z content.RYWALE albo tarcza z inicjałami."""
    if druzyna is None:
        return ""
    if druzyna.get("nasza"):
        if jest_plik(C.KLUB["herb"]):
            return f'<img class="{klasa}" src="{p}img/{e(C.KLUB["herb"])}" alt="" aria-hidden="true">'
        return herb_nasz_svg(klasa)
    r = druzyna.get("rywal") or {}
    if jest_plik(r.get("herb")):
        return f'<img class="{klasa}" src="{p}img/{e(r["herb"])}" alt="" aria-hidden="true" loading="lazy">'
    return herb_svg(inicjaly(druzyna["krotko"]), r.get("kolor", "#3A4A63"), klasa)


# ---------------------------------------------------------------------
# Drobne elementy
# ---------------------------------------------------------------------
def sety_html(m):
    """Chipy setów; wygrany przez nas set jest wyróżniony."""
    if not m.get("sety"):
        return ""
    chipy = []
    for s in m["sety"]:
        try:
            a, b = (int(x) for x in s.split(":"))
        except ValueError:
            chipy.append(f"<span>{e(s)}</span>")
            continue
        nasz = (a > b) if m["u_siebie"] else (b > a)
        chipy.append(f'<span class="{"w" if nasz else ""}">{e(s)}</span>')
    return f'<div class="sety" aria-label="Wyniki setów">{"".join(chipy)}</div>'


def prezentuje(sekcja, p):
    """„Prezentowane przez [sponsor]” – jeśli w SPONSORZY ustawiono "prezentuje"."""
    for s in C.SPONSORZY.values():
        if s.get("prezentuje") == sekcja:
            logo = img(p, s.get("logo"), s["nazwa"], "prezentuje__logo", sizes="60px") or f"<strong>{e(s['nazwa'])}</strong>"
            return f'<div class="prezentuje">Prezentowane przez {logo}</div>'
    return ""


def naglowek_sekcji(tytul, akcent="", link=None, link_tekst="", poziom="h2", id_=""):
    a = f" <span>{e(akcent)}</span>" if akcent else ""
    l = f'<a class="sekcja__link" href="{link}">{e(link_tekst)}</a>' if link else ""
    i = f' id="{id_}"' if id_ else ""
    return f'<div class="sekcja__glowa"><{poziom} class="sekcja__tytul"{i}>{e(tytul)}{a}</{poziom}>{l}</div>'


def zdjecie_naglowka(p, klucz):
    """Zdjęcie z content.ZDJECIA_NAGLOWKOW (albo bezpośrednia ścieżka w img/). Brak pliku = pusty tekst."""
    sciezka = C.ZDJECIA_NAGLOWKOW.get(klucz, klucz)
    return img(p, sciezka, "", "plakat__foto-img", lazy=False)


def plakat_podstrony(p, tytul, podtytul="", zdjecie=None, wariant=""):
    """
    Nagłówek podstrony w stylu plakatu.
    zdjecie: klucz z content.ZDJECIA_NAGLOWKOW (np. "terminarz") albo ścieżka w img/.
    Gdy pliku nie ma – sam tytuł na granatowym tle.
    """
    foto = zdjecie_naglowka(p, zdjecie) if zdjecie else ""
    return f"""
<section class="plakat {wariant}{' plakat--z-foto' if foto else ''}">
  {f'<div class="plakat__tlo" aria-hidden="true">{foto}</div>' if foto else ''}
  <div class="kontener">
    {f'<p class="plakat__nad">{e(podtytul)}</p>' if podtytul else ''}
    <h1 class="plakat__tytul">{e(tytul)}</h1>
  </div>
</section>"""


# ---------------------------------------------------------------------
# Górna belka – mini-tablica z licznikiem
#   Każdy kandydat (ostatni wynik, najbliższe mecze) jest w <template>.
#   JavaScript sam wybiera właściwy wg aktualnego czasu – dzięki temu
#   belka jest aktualna nawet między przebudowami strony.
# ---------------------------------------------------------------------
def belka(p, kandydaci):
    szablony = []
    for m in kandydaci:
        gosp, gosc = m["strony"]
        opis = f'{DNI_KROTKO[m["data"].weekday()]} {m["data"].strftime("%d.%m")}'
        if m.get("godzina"):
            opis += f' · {m["godzina"]}'
        if m.get("wynik"):  # wynik jest w środku zamiast „VS”, po prawej – wygrana/porażka
            prawa = f'<span class="belka__wynik">{"Wygrana" if m["wygrana"] else "Porażka"}</span>'
        else:
            prawa = ('<span class="licznik" data-licznik>'
                     '<span data-j="d">0<small>D</small></span><span data-j="h">00<small>G</small></span>'
                     '<span data-j="m">00<small>M</small></span><span data-j="s">00<small>S</small></span></span>')
        szablony.append(
            f'<template data-start="{iso_pl(m["data"], m.get("godzina"))}" '
            f'data-godzina="{"1" if m.get("godzina") else "0"}" data-rozegrany="{"1" if m.get("wynik") else "0"}">'
            f'<a class="belka__mecz" href="{p}terminarz.html">'
            f'{herb(p, gosp, "belka__herb")}<span class="belka__vs">{e(m["wynik"]) if m.get("wynik") else "VS"}</span>'
            f'{herb(p, gosc, "belka__herb") if gosc else ""}'
            f'<span class="belka__info">{e(opis)}<span class="ukryte"> {e(gosp["krotko"])} – {e(gosc["krotko"] if gosc else "")}</span></span></a>'
            f'{prawa}</template>')
    return f"""
<div class="belka" role="region" aria-label="Najbliższy mecz">
  <div class="kontener">
    <div class="belka__tablica" data-belka>{''.join(szablony)}</div>
    <nav class="belka__social" aria-label="Media społecznościowe">{social_linki("belka")}</nav>
  </div>
</div>"""


# ---------------------------------------------------------------------
# Układ każdej podstrony
# ---------------------------------------------------------------------
_CZCIONKI = None


def czcionki_css(p):
    """Czcionki wpisane prosto w <head> – o jedno blokujące pobranie mniej (szybsza strona na telefonie)."""
    global _CZCIONKI
    if _CZCIONKI is None:
        import os
        sciezka = os.path.join(os.path.dirname(os.path.abspath(__file__)), "zasoby", "fonty.css")
        _CZCIONKI = re.sub(r"/\*.*?\*/", "", open(sciezka, encoding="utf-8").read(), flags=re.S).strip()
    return _CZCIONKI.replace("url(fonty/", f"url({p}zasoby/fonty/")


def analityka_konfig():
    """GA4 / Meta Pixel – tylko gdy w content.py wpisano identyfikator. Same skrypty ładuje main.js po zgodzie odwiedzającego."""
    A = getattr(C, "ANALITYKA", None) or {}
    if not (A.get("ga4") or A.get("meta_pixel")):
        return ""
    dane = json.dumps({"ga4": A.get("ga4"), "pixel": A.get("meta_pixel")})
    return f"<script>window.ANALITYKA={dane}</script>\n"


def glowa(pelny_tytul, opis, p, wersja, kolor="#002F6C", ikona=None):
    return f"""<!doctype html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(pelny_tytul)}</title>
<meta name="description" content="{e(opis)}">
<meta name="theme-color" content="{kolor}">
<meta property="og:title" content="{e(pelny_tytul)}">
<meta property="og:description" content="{e(opis)}">
<meta property="og:locale" content="pl_PL">
{f'<link rel="icon" href="{p}{ikona}">' if ikona else f'''<link rel="icon" href="{p}favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{p}img/favicon-32.png">'''}
<link rel="apple-touch-icon" href="{p}img/apple-touch-icon.png">
<link rel="manifest" href="{p}site.webmanifest">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Volley Kobyłka">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<link rel="preload" href="{p}zasoby/fonty/bebas-neue-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{p}zasoby/fonty/bebas-neue-latin-ext-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{p}zasoby/fonty/barlow-condensed-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<style>{czcionki_css(p)}</style>
<link rel="stylesheet" href="{p}zasoby/style.css?v={wersja}">
<script>document.documentElement.classList.add('js');try{{var w=+localStorage.getItem('wizyta')||0,t=Date.now();if(t-w<432e5)document.documentElement.classList.add('szybko');localStorage.setItem('wizyta',t)}}catch(e){{}}try{{var c=localStorage.getItem('czcionka');if(c==='1'||c==='2')document.documentElement.setAttribute('data-czcionka',c)}}catch(e){{}}</script>
{analityka_konfig()}<script src="{p}zasoby/main.js?v={wersja}" defer></script>
</head>"""


def logo_druzyny(p, wysokosc=48):
    return (f'<img src="{p}img/{e(C.KLUB["herb"])}" alt="" height="{wysokosc}">'
            if jest_plik(C.KLUB["herb"]) else herb_nasz_svg())


def dolny_pasek(p, aktywna):
    """Pasek nawigacji na dole ekranu telefonu – jak w aplikacji."""
    ikony = {
        "mecze": '<path d="M7 3v3M17 3v3M4 9h16M5 6h14a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1Z"/>',
        "tabela": '<path d="M5 20V10M12 20V4M19 20v-7"/>',
        "kadra": '<circle cx="9" cy="8" r="3.2"/><path d="M3.5 19c.6-3.3 2.8-5 5.5-5s4.9 1.7 5.5 5"/><circle cx="17" cy="9" r="2.4"/><path d="M15.5 14.2c2.5-.2 4.4 1.3 5 4.3"/>',
        "newsy": '<path d="M5 4h11v16H6a1 1 0 0 1-1-1Z"/><path d="M16 8h3v10a2 2 0 0 1-2 2h-1M8 8h5M8 12h5M8 16h3"/>',
        "akademia": '<circle cx="12" cy="12" r="8.5"/><path d="M12 3.5c-3 2.5-3 14.5 0 17M3.8 10c4-1.5 12.4-1.5 16.4 0M5 16.5c4-2 10-2 14 0"/>',
    }
    pozycje = [("terminarz.html", "Mecze", "mecze"), ("terminarz.html#tabela", "Tabela", "tabela"),
               ("druzyny.html", "Kadra", "kadra"), ("aktualnosci.html", "Newsy", "newsy")]
    linki = "".join(
        f'<a href="{p}{h}"{" aria-current=page" if h == aktywna else ""}>'
        f'<svg viewBox="0 0 24 24" aria-hidden="true">{ikony[i]}</svg><span>{n}</span></a>' for h, n, i in pozycje)
    return f'<nav class="dolny-pasek" aria-label="Szybka nawigacja">{linki}</nav>'


def uklad(tytul, opis, tresc, aktywna, p, belka_html, wersja, pelny=None):
    """Część DRUŻYNY (Easy Wrap Volley Kobyłka): własne logo, menu i FB/IG/YT."""
    menu = ""
    for plik, nazwa, glowne in menu_pozycje():
        biezaca = ' aria-current="page"' if plik == aktywna else ""
        klasa = "" if glowne else ' class="menu__dodatkowe"'
        menu += f'<li{klasa}><a href="{p}{plik}"{biezaca}>{e(nazwa)}</a></li>'
    skroty = "".join(f'<li><a href="{p}{plik}">{e(nazwa)}</a></li>'
                     for plik, nazwa, glowne in menu_pozycje() if not glowne and plik != START_DRUZYNY)
    pelny_tytul = pelny or (C.KLUB.get("tytul_glowny", C.KLUB["nazwa"]) if aktywna == START_DRUZYNY else f"{tytul} – {C.KLUB['nazwa']}")
    rok = date.today().year
    return f"""{glowa(pelny_tytul, opis, p, wersja)}
<body class="strefa-druzyna">
<a class="przeskocz" href="#tresc">Przejdź do treści</a>
{belka_html}
{naglowek_klubu(p, aktywna)}
<main id="tresc">
{tresc}
</main>
{dolny_pasek(p, aktywna)}
{stopka_klubu(p, APLIKACJA_HTML + przyjaciele_html())}
</body>
</html>
"""


# Menu Akademii – jedna strona, przewijanie do sekcji
MENU_AKADEMII = [("o-akademii", "O Akademii"), ("cennik", "Cennik"), ("plan", "Plan treningów"),
                 ("zapisy", "Zapisy"), ("aktualnosci", "Aktualności"), ("kontakt", "Kontakt")]


def uklad_akademii(tytul, opis, tresc, p, wersja, aktualnosci=False, kotwice=None):
    """Część AKADEMII SIATKÓWKI VOLLEY: własne logo, menu, stopka i tylko Facebook.
    p = "" dla akademia.html, "../" dla podstron (np. aktualności Akademii)."""
    A = C.AKADEMIA
    k_ = kotwice if kotwice is not None else ("" if not p else f"{p}akademia.html")   # kotwice → strona główna Akademii
    menu = "".join(f'<li><a href="{k_}#{k}">{e(n)}</a></li>' for k, n in MENU_AKADEMII
                   if k != "aktualnosci" or aktualnosci)
    logo = (f'<img src="{p}img/{e(A["logo"])}" alt="" width="52" height="52">' if jest_plik(A.get("logo")) else "")
    k = A.get("koordynator") or {}
    kontakt = "<br>".join(x for x in [
        e(k.get("imie") or ""),
        f'<a href="tel:{tel_link(k["telefon"])}">{e(k["telefon"])}</a>' if k.get("telefon") else "",
        f'<a href="mailto:{e(k["email"])}">{e(k["email"])}</a>' if k.get("email") else ""] if x)
    rok = date.today().year
    return f"""{glowa(f"{tytul}", opis, p, wersja, kolor="#1C6FD1", ikona=A.get("logo") and "img/" + A["logo"] or None)}
<body class="strefa-akademia">
<a class="przeskocz" href="#tresc">Przejdź do treści</a>
<div class="belka belka--akademia" role="region" aria-label="Powrót do strony klubu"><div class="kontener">
  <a class="belka__wroc" href="{p or './'}">← volleykobylka.pl</a>
</div></div>
<header class="naglowek naglowek--akademia">
  <div class="kontener">
    <a class="logo" href="{k_ or '#tresc'}">{logo}<span class="logo__tekst">Akademia Siatkówki<small>Volley · Kobyłka</small></span></a>
    <button class="app-przycisk" type="button" data-instaluj data-aplikacja hidden aria-label="Zainstaluj aplikację Volley Kobyłka" title="Zainstaluj aplikację"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="2.5" width="12" height="19" rx="2.5"/><path d="M12 7v7m-3-3 3 3 3-3"/></svg><span class="app-przycisk__tekst">Aplikacja</span></button>
    <button class="czcionka-przycisk" type="button" aria-label="A+ – powiększ tekst na stronie" title="Powiększ tekst"><span class="czcionka-przycisk__a" aria-hidden="true">A</span><span class="czcionka-przycisk__plus" aria-hidden="true">+</span></button>
    <button class="menu-przycisk" aria-expanded="false" aria-controls="menu"><span></span><span></span><span></span><span class="ukryte">Menu</span></button>
    <nav class="menu" id="menu" aria-label="Menu Akademii"><ul>{menu}<li class="menu__app" data-aplikacja hidden><a href="#" data-instaluj>Pobierz aplikację na telefon</a></li></ul></nav>
  </div>
</header>
<main id="tresc">
{tresc}
</main>
{f'<div class="ak-pasek" data-ak-pasek role="region" aria-label="Szybki kontakt"><a class="ak-pasek__tel" href="tel:{tel_link(k["telefon"])}">Zadzwoń</a><a class="ak-pasek__zapis" href="{k_}#zapisy">Umów bezpłatny trening próbny</a></div>' if k.get("telefon") else ""}
<footer class="stopka stopka--akademia" id="kontakt">
  <div class="kontener">
    <div class="stopka__kolumny">
      <div><h2>{e(A['nazwa'])}</h2><p>Hala przy PSP nr 3 w Kobyłce<br>ul. Załuskiego 57, 05-230 Kobyłka</p></div>
      <div><h2>Kontakt</h2><p>{kontakt}</p></div>
      <div><h2>Obserwuj</h2><ul class="stopka__social">{social_linki("stopka", True, {"facebook": A.get("facebook")}, "Akademii")}</ul></div>
      <div><h2>Na skróty</h2><ul>
        <li><a href="{k_}#zapisy">Zapisy na trening próbny</a></li>
        <li><a href="{k_}#ochrona">Standardy ochrony małoletnich</a></li>
        {"".join(f'<li><a href="{p}siatkowka-dla-dzieci-{k}.html">Siatkówka dla dzieci – {n}</a></li>' for k, n in
                 [("kobylka", "Kobyłka"), ("wolomin", "Wołomin"), ("marki", "Marki"), ("zielonka", "Zielonka"), ("radzymin", "Radzymin")]
                 if k in (A.get("strony_lokalne") or []))}
        <li><a href="{p}{START_DRUZYNY}">Easy Wrap Volley Kobyłka →</a></li></ul></div>
    </div>
    {APLIKACJA_HTML}{przyjaciele_html()}<p class="stopka__lokalnie">{TEKST_LOKALNY}</p>
    <div class="stopka__dol"><span>© {rok} {e(C.KLUB['nazwa_prawna'])} · <a href="{p or './'}">volleykobylka.pl</a></span>
      {licznik_html()}
      <a href="{p}polityka-prywatnosci.html">Polityka prywatności i cookies</a></div>
  </div>
</footer>
</body>
</html>
"""


def karta_meczu_domowego(p, m):
    """Strona główna: karta najbliższego meczu domowego (data, rywal, godzina, hala)."""
    if not m:
        return f"""<div class="sg-mecz sg-mecz--brak"><p class="sg-mecz__nad">Najbliższy mecz domowy</p>
      <p class="sg-mecz__brak">Terminy kolejnych meczów domowych pojawią się wkrótce.</p>
      <a class="btn btn--zolty" href="{p}terminarz.html">Terminarz i wyniki →</a></div>"""
    gosp, gosc = m["strony"]
    d = m["data"]
    godz = f'godz. <strong>{e(m["godzina"])}</strong>' if m.get("godzina") else "godzina wkrótce"
    adres = adres_meczu(m)
    link = f'{p}{adres}' if adres else f"{p}terminarz.html"
    return f"""<article class="sg-mecz">
      <p class="sg-mecz__nad">Najbliższy mecz domowy · {e(C.DRUZYNY['seniorki']['liga'])}</p>
      <div class="sg-mecz__druzyny">
        <span class="sg-mecz__druzyna">{herb(p, gosp, "sg-mecz__herb")}<strong>{e(gosp["nazwa"])}</strong></span>
        <span class="sg-mecz__vs">vs</span>
        <span class="sg-mecz__druzyna">{herb(p, gosc, "sg-mecz__herb")}<strong>{e(gosc["nazwa"])}</strong></span>
      </div>
      <ul class="sg-mecz__fakty">
        <li><strong>{DNI[d.weekday()]}, {data_pl(d)}</strong></li><li>{godz}</li>
        <li>Hala Publicznej Szkoły Podstawowej nr 3 w Kobyłce, ul. ks. Marcina Załuskiego 57</li>
      </ul>
      <div class="sg-mecz__przyciski"><a class="btn btn--zolty" href="{link}">Szczegóły meczu →</a>
        <a class="btn btn--obrys-jasny" href="{p}terminarz.html">Cały terminarz</a></div>
    </article>"""


def strona_wyboru(p, wersja, mecz_domowy=None, partnerzy=""):
    """volleykobylka.pl – nagłówek, dwa kafle (Akademia | 2. liga i biznes), pod nimi liczby, mecz, Akademia, partnerzy."""
    A = C.AKADEMIA
    G_ = getattr(C, "STRONA_GLOWNA", None) or {}
    logo_ak = (f'<img class="sg-kafel__logo" src="{p}img/{e(A["logo"])}" alt="Logo Akademii Siatkówki Volley z Kobyłki" width="260" height="260">'
               if jest_plik(A.get("logo")) else "")
    herb_klubu = (f'<img src="{p}img/{e(C.KLUB["herb"])}" alt="Herb klubu Volley Kobyłka" height="44">'
                  if jest_plik(C.KLUB["herb"]) else herb_nasz_svg())
    def tlo(klucz, alt):
        f = G_.get(klucz)
        if f and jest_plik(f):
            return f'<img class="sg-kafel__tlo" src="{p}img/{e(f)}" alt="{e(alt)}" fetchpriority="high">'
        return ""
    tlo_ak = tlo("foto_akademia", "Trening siatkówki dziewczynek z Akademii Siatkówki Volley w hali w Kobyłce")
    tlo_dr = tlo("foto_druzyna", "Drużyna Easy Wrap Volley Kobyłka po meczu 2. ligi kobiet w hali")
    rok = date.today().year
    k = A.get("koordynator") or {}
    tel_ak = (f'<a class="btn btn--obrys-jasny" href="tel:{tel_link(k["telefon"])}">Zadzwoń: {e(k["telefon"])}</a>'
              if k.get("telefon") else "")
    G = getattr(C, "OPINIE_GOOGLE", None) or {}
    zaufanie = "".join(f"<li>{x}</li>" for x in [
        (f'<a href="{e(G["link"])}" target="_blank" rel="noopener">★ {e(G["ocena"])} w Google</a>' if G.get("link") else None),
        "Standardy Ochrony Małoletnich", "Pierwszy trening bezpłatny"] if x)
    nazwy = {"kobylka": "Kobyłka", "wolomin": "Wołomin", "marki": "Marki", "zielonka": "Zielonka", "radzymin": "Radzymin"}
    miasta = ", ".join(f'<a href="{p}siatkowka-dla-dzieci-{k_}.html">{n}</a>' for k_, n in nazwy.items()
                       if k_ in (A.get("strony_lokalne") or [])) or "Kobyłka i okolice"
    menu = [("", "Strona główna"), ("akademia.html", "Akademia Siatkówki"), ("biznes.html", "2. Liga &amp; Sponsoring"),
            ("terminarz.html", "Terminarz"), ("kontakt.html", "Kontakt")]
    linki = "".join(f'<li><a href="{p}{h or ""}"{" aria-current=\"page\"" if not h else ""}>{t}</a></li>' for h, t in menu)
    return f"""{glowa("Volley Kobyłka – siatkówka dla dzieci i 2. liga kobiet w Kobyłce",
                 "Volley Kobyłka: Akademia Siatkówki dla dziewczynek z klas 3–6 (bezpłatny trening próbny) i drużyna "
                 "Easy Wrap Volley Kobyłka w 2. lidze kobiet. Mecze, terminarz i oferta dla sponsorów.",
                 p, wersja)}
<body class="strefa-wybor">
<a class="przeskocz" href="#tresc">Przejdź do treści</a>
<main id="tresc">
<h1 class="ukryte">Volley Kobyłka – Akademia Siatkówki dla dzieci i Easy Wrap Volley w 2. lidze kobiet</h1>
<div class="sg-hero">
  <a class="sg-kafel sg-kafel--akademia{' sg-kafel--foto' if tlo_ak else ''}" href="{p}akademia.html">
    {tlo_ak}{'' if tlo_ak else logo_ak}
    <span class="sg-kafel__tresc">
      <span class="sg-kafel__nad">Dla dziewczynek z klas 3–6 · Kobyłka</span>
      <span class="sg-kafel__tytul">Akademia Siatkówki Volley</span>
      <span class="sg-kafel__opis">Treningi siatkówki w Kobyłce prowadzone przez zawodniczkę 2. ligi. Ruch, przyjaźnie, pewność siebie i ścieżka aż do 2. ligi.</span>
      <span class="btn btn--zolty sg-kafel__cta">Zapisz córkę na bezpłatny trening →</span>
    </span>
  </a>
  <a class="sg-kafel sg-kafel--druzyna{' sg-kafel--foto' if tlo_dr else ''}" href="{p}biznes.html">
    {tlo_dr}
    <span class="sg-kafel__tresc">
      <span class="sg-kafel__nad">2. liga kobiet PZPS · współpraca dla firm</span>
      <span class="sg-kafel__tytul">Volley &amp; Biznes</span>
      <span class="sg-kafel__opis">Emocje na szczeblu centralnym i skuteczna reklama Twojej firmy na koszulkach, w hali i w mediach społecznościowych.</span>
      <span class="btn btn--bialy sg-kafel__cta">Poznaj drużynę i ofertę dla firm →</span>
    </span>
  </a>
</div>
<p class="wybor__seo ukryte">Volley Kobyłka ({e(C.KLUB['nazwa_prawna'])}) to drużyna kobiet Easy Wrap Volley Kobyłka grająca w 2. lidze
  oraz Akademia Siatkówki Volley – treningi siatkówki dla dzieci (dziewczęta z klas 3–6). Mecze i treningi odbywają się w hali
  przy PSP nr 3 w Kobyłce, ul. Załuskiego 57 (blisko Wołomina, Marek, Zielonki i Radzymina).</p>
<p class="wybor__dol"><span>© {rok} {e(C.KLUB['nazwa_prawna'])}</span>{licznik_html()}<a href="{p}kontakt.html">Kontakt</a><a href="{p}polityka-prywatnosci.html">Polityka prywatności</a></p>
</main>
</body>
</html>
"""


def _mecz_pl(n):
    return "meczu" if n == 1 else "meczach"


def _sg_naglowek(p, menu, cta_href, cta_tekst):
    """Nagłówek strony głównej i strony dla firm: logo, menu (skróty do sekcji), jeden przycisk akcji, menu na telefonie."""
    herb = (f'<img src="{p}img/{e(C.KLUB["herb"])}" alt="" height="44">' if jest_plik(C.KLUB["herb"]) else herb_nasz_svg())
    linki = "".join(f'<li><a href="{h if h.startswith("#") else p + h}">{t}</a></li>' for h, t in menu)
    return f"""<header class="sg-naglowek">
  <div class="sg-naglowek__kontener">
    <a class="sg-naglowek__logo" href="{p or './'}" aria-label="Volley Kobyłka – strona główna">{herb}<span>VOLLEY KOBYŁKA</span></a>
    <nav class="sg-nav" aria-label="Menu główne"><ul>{linki}</ul></nav>
    <a class="btn btn--zolty sg-naglowek__cta" href="{cta_href if cta_href.startswith('#') else p + cta_href}">{cta_tekst}</a>
    <details class="sg-menu"><summary aria-label="Otwórz menu"><span></span><span></span><span></span></summary>
      <ul>{linki}</ul></details>
  </div>
</header>"""


def _gl_duza_liczba(Z):
    """Duża liczba zasięgu. W HTML jest wartość końcowa; main.js (data-licznik) animuje ją od zera tylko przy pierwszym
    wejściu w widok i tylko gdy odwiedzający nie ograniczył ruchu. Czytniki ekranu dostają zwykły tekst."""
    if not Z.get("lacznie_liczba"):
        return f'<p class="gl-duza">{e(Z.get("lacznie", ""))}</p>'
    return (f'<p class="gl-duza"><span aria-hidden="true" data-licznik="{Z["lacznie_liczba"]}" '
            f'data-jednostka="{e(Z.get("lacznie_jednostka", ""))}">{e(Z["lacznie"])}</span>'
            f'<span class="ukryte">{e(Z["lacznie"])}</span></p>')


def _obraz_promocji(p, x):
    """Obraz w karcie „Jak promujemy”: zdjęcie lub grafika klubu z podpisem albo makieta strony z logotypami partnerów."""
    if x.get("mock") == "www":
        loga = ""
        for k in ("easy-wrap", "miasto", "pit-radwar"):
            s = C.SPONSORZY.get(k)
            if s:
                loga += img(p, s.get("logo"), "", "gl-www__logo", sizes="78px") or ""
        reszta = "".join('<span class="gl-www__kropka"></span>' for _ in range(5))
        return (f'<div class="gl-www" role="img" aria-label="{e(x["alt"])}"><div class="gl-www__pasek"><span></span><span></span><span></span>'
                f'<em>volleykobylka.pl</em></div><div class="gl-www__tresc"><b>PARTNERZY</b><div class="gl-www__loga">{loga}</div>'
                f'<div class="gl-www__reszta">{reszta}</div></div></div>')
    f = x.get("foto")
    if not (f and jest_plik(f)):
        return f'<span class="gl-karta__ikona" aria-hidden="true">{x.get("ikona", "★")}</span>'
    poz = f' gl-karta__etykieta--{x["pozycja"]}' if x.get("pozycja") else ""
    etykieta = f'<span class="gl-karta__etykieta{poz}">{e(x["etykieta"])}</span>' if x.get("etykieta") else ""
    obraz = img(p, f, x["alt"], "gl-karta__foto")
    if x.get("kadr"):
        obraz = obraz.replace('<img class="gl-karta__foto"', f'<img class="gl-karta__foto" style="object-position:{e(x["kadr"])}"', 1)
    return obraz + etykieta


def _karty_promocji(p, pelne=False):
    """Osiem kart „Jak promujemy partnerów”. pelne=True (strona dla firm): z korzyścią dla partnera."""
    karty = ""
    for i, x in enumerate(getattr(C, "PROMOCJA", []), 1):
        opis = x["opis"] if pelne else x.get("krotko", x["opis"])
        korzysc = (f'<p class="gl-karta__korzysc"><strong>Korzyść:</strong> {e(x["korzysc"])}</p>' if pelne and x.get("korzysc") else "")
        karty += (f'<li class="gl-karta"><div class="gl-karta__obraz">{_obraz_promocji(p, x)}<span class="gl-karta__nr">{i:02d}</span></div>'
                  f'<div class="gl-karta__tresc"><h3>{e(x["tytul"])}</h3><p>{e(opis)}</p>{korzysc}</div></li>')
    return karty


def _gl_stopka(p, pasek_biznes=True, cta_href="#wspolpraca", kontakt_akademii=True):
    """Stopka strony głównej i strony dla firm. pasek_biznes: żółta ramka „VOLLEY & BIZNES” z przyciskiem."""
    k = C.AKADEMIA.get("koordynator") or {}
    rok = date.today().year
    tel_firm = C.KLUB.get("telefon")
    kontakt_firm = (f'Telefon: <a href="tel:{tel_link(tel_firm)}"><strong>{e(tel_firm)}</strong></a> · ' if tel_firm else "")
    ak_tel = (f'Akademia: <a href="tel:{tel_link(k["telefon"])}">{e(k["telefon"])}</a><br>' if k.get("telefon") and kontakt_akademii else "")
    ak_mail = (f'<a href="mailto:{e(k["email"])}">{e(k["email"])}</a><br>' if k.get("email") and kontakt_akademii else "")
    biznes = (f"""<div class="gl-biznes">
      <div><p class="gl-biznes__nazwa">VOLLEY &amp; BIZNES</p>
        <p class="gl-biznes__kontakt">{kontakt_firm}E-mail: <a href="mailto:{e(C.KLUB["email"])}"><strong>{e(C.KLUB["email"])}</strong></a></p></div>
      <a class="btn btn--zolty" href="{cta_href}">Porozmawiajmy o współpracy</a>
    </div>""" if pasek_biznes else "")
    return f"""<footer class="gl-stopka" id="kontakt">
  <div class="kontener">
    {biznes}
    <div class="gl-stopka__kolumny">
      <div><strong>{e(C.KLUB["nazwa_prawna"])}</strong><br>{e(C.KLUB["adres"])}<br>KRS {e(C.KLUB["krs"])} · NIP {e(C.KLUB["nip"])}</div>
      <div><strong>Kontakt</strong><br>{ak_tel}{ak_mail}<a href="mailto:{e(C.KLUB["email"])}">{e(C.KLUB["email"])}</a></div>
      <div><strong>Na skróty</strong><br><a href="{p}akademia.html">Akademia</a> · <a href="{p}{START_DRUZYNY}">2 Liga</a> · <a href="{p}terminarz.html">Terminarz</a><br>
        <a href="{p}biznes.html">Strona dla firm</a> · <a href="{p}akademia.html#ochrona">Ochrona małoletnich</a></div>
    </div>
    <ul class="gl-stopka__social">{social_linki("stopka", True)}</ul>
    <div class="gl-stopka__dol"><span>© {rok} {e(C.KLUB["nazwa_prawna"])} · <a href="{p or './'}">volleykobylka.pl</a></span>{licznik_html()}
      <a href="{p}polityka-prywatnosci.html">Polityka prywatności i cookies</a></div>
  </div>
</footer>"""


def strona_glowna_c(p, wersja, liga=None, partnerzy="", formularz="", newsy=()):
    """volleykobylka.pl – strona główna (wariant C): hero z trzema przyciskami, liczby zasięgu, pasek Akademii,
    „Jak promujemy partnerów”, partnerzy, formularz współpracy, 2. liga, kamienie milowe, opinie, aktualności, stopka.
    Sekcje bez prawdziwych danych (kamienie milowe, opinie) się nie pokazują."""
    G = getattr(C, "STRONA_GLOWNA_C", None) or {}
    Z = getattr(C, "ZASIEGI_GLOWNA", None) or {}
    ZZ = getattr(C, "ZASIEGI", None) or {}
    A = C.AKADEMIA
    k = A.get("koordynator") or {}
    rok = date.today().year
    herb_klubu = (f'<img src="{p}img/{e(C.KLUB["herb"])}" alt="" height="44">'
                  if jest_plik(C.KLUB["herb"]) else herb_nasz_svg())
    menu = [("akademia.html", "Akademia"), (START_DRUZYNY, "2 Liga"), ("#wspolpraca", "Współpraca"),
            ("#aktualnosci", "Aktualności"), ("#kontakt", "Kontakt")]
    foto = G.get("foto")
    hero_foto = img(p, foto, G.get("foto_alt", ""), "gl-hero__tlo", lazy=False) if foto else ""

    # --- liczby zasięgu ---
    lista_liczb = "".join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in Z.get("lista", []))
    liczby = f"""<section class="gl-liczby" aria-labelledby="gl-liczby-h">
  <div class="kontener gl-liczby__siatka">
    <div><p class="gl-nad" id="gl-liczby-h">Zasięg mediów klubu</p>
      {_gl_duza_liczba(ZZ)}<p class="gl-liczby__opis">{e(Z.get("opis", ""))}</p></div>
    <div><dl class="gl-liczby__lista">{lista_liczb}</dl>
      <p class="gl-zrodlo">Źródło: {e(ZZ.get("zrodlo", ""))}, {e(ZZ.get("okres", ""))}. To liczba wyświetleń treści, nie liczba unikalnych osób.</p></div>
  </div>
</section>""" if Z else ""

    # --- pasek Akademii ---
    google = getattr(C, "OPINIE_GOOGLE", None) or {}
    ocena = (f'<a class="gl-akademia__google" href="{e(google["link"])}" target="_blank" rel="noopener">'
             f'★ {e(google["ocena"])} w Google · {e(google["liczba"])} opinii</a>' if google.get("link") else "")
    akademia = f"""<section class="gl-akademia" id="akademia" aria-labelledby="gl-akademia-h">
  <div class="kontener gl-akademia__siatka">
    <div><p class="gl-nad gl-nad--jasny">{e(G.get("akademia_nad", ""))}</p>
      <h2 id="gl-akademia-h">{e(G.get("akademia_tytul", ""))}</h2>
      <p class="gl-akademia__opis">{e(G.get("akademia_opis", ""))}</p>{ocena}</div>
    <div class="gl-akademia__przyciski"><a class="btn btn--zolty" href="{p}akademia.html#zapisy">Umów bezpłatny trening próbny</a>
      <a class="gl-akademia__link" href="{p}akademia.html">Więcej o Akademii →</a></div>
  </div>
</section>"""

    # --- Jak promujemy partnerów (skrót; pełna wersja na stronie dla firm) ---
    karty = _karty_promocji(p, pelne=False)
    promocja = f"""<section class="gl-promocja" id="promocja" aria-labelledby="gl-promocja-h">
  <div class="kontener">
    <p class="gl-nad gl-nad--ciemny">Dla firm</p>
    <h2 class="gl-h2" id="gl-promocja-h">Jak promujemy partnerów</h2>
    <ul class="gl-promocja__lista" tabindex="0" aria-label="Formy promocji partnerów (przewiń w bok)">{karty}</ul>
    <p class="gl-promocja__link"><a class="sekcja__link" href="{p}biznes.html">Zobacz stronę dla firm</a></p>
  </div>
</section>""" if karty else ""

    # --- Partnerzy ---
    partnerzy_html = (f'<section class="gl-partnerzy" id="partnerzy" aria-labelledby="gl-partnerzy-h"><div class="kontener">'
                      f'<h2 class="gl-h2" id="gl-partnerzy-h">Partnerzy</h2>{partnerzy}</div></section>') if partnerzy else ""

    # --- Porozmawiajmy o współpracy ---
    punkty = "".join(f"<li>{e(x)}</li>" for x in G.get("wspolpraca_punkty", []))
    wspolpraca = f"""<section class="gl-wspolpraca" id="wspolpraca" aria-labelledby="gl-wspolpraca-h">
  <div class="kontener gl-wspolpraca__siatka">
    <div><h2 id="gl-wspolpraca-h">Porozmawiajmy o współpracy</h2>
      <p class="gl-wspolpraca__opis">Opowiemy, jak możemy promować Państwa firmę: na meczach 2 ligi, w mediach klubu i w Akademii. Formy współpracy dopasujemy do Państwa celów.</p>
      {f'<ul class="gl-wspolpraca__punkty">{punkty}</ul>' if punkty else ''}
      <p class="gl-wspolpraca__link"><a href="{p}biznes.html">Zobacz stronę dla firm →</a></p></div>
    <div>{formularz}</div>
  </div>
</section>""" if formularz else ""

    # --- 2 Liga Kobiet ---
    staty = ""
    if liga and liga.get("miejsce"):
        staty += (f'<div><strong>{liga["miejsce"]}.</strong><span>miejsce w tabeli po {liga["mecze"]} {_mecz_pl(liga["mecze"])}'
                  f'{f", {e(liga["pkt"])} pkt" if liga.get("pkt") not in (None, "") else ""}</span></div>')
    if liga and liga.get("kadra"):
        staty += f'<div><strong>{liga["kadra"]}</strong><span>zawodniczek w kadrze</span></div>'
    if C.KLUB.get("wstep_wolny"):
        staty += '<div><strong>0 zł</strong><span>wstęp na mecze domowe</span></div>'
    stan = (f'<p class="gl-zrodlo gl-zrodlo--jasny">Tabela 2. ligi kobiet, stan na {e(liga["stan"])}.</p>'
            if liga and liga.get("miejsce") and liga.get("stan") else "")
    foto_liga = "promocja/mvp-meczu.webp"
    liga_html = f"""<section class="gl-liga" id="liga" aria-labelledby="gl-liga-h">
  <div class="kontener gl-liga__siatka">
    <div><p class="gl-nad">Easy Wrap Volley Kobyłka</p>
      <h2 id="gl-liga-h">2 Liga Kobiet</h2>
      <p class="gl-liga__opis">Szczebel centralny Polskiego Związku Piłki Siatkowej. Mecze domowe w hali w Kobyłce, ze spikerem i telebimem.
        Do tego poziomu chcemy prowadzić dziewczynki z naszej Akademii.</p>
      {f'<div class="gl-liga__staty">{staty}</div>' if staty else ''}{stan}
      <a class="btn btn--zolty" href="{p}{START_DRUZYNY}">Poznaj drużynę</a></div>
    {img(p, foto_liga, "Wręczenie nagrody MVP meczu zawodniczce Easy Wrap Volley Kobyłka", "gl-liga__foto")}
  </div>
</section>"""

    # --- Kamienie milowe (tylko potwierdzone lata, minimum 3) ---
    mil = [x for x in getattr(C, "KAMIENIE_MILOWE", []) if x.get("rok")]
    historia = ""
    if len(mil) >= 3:
        kk = "".join(
            f'<li class="gl-mil">{img(p, x.get("foto"), "", "gl-mil__foto") if x.get("foto") and jest_plik(x.get("foto")) else ""}'
            f'<div class="gl-mil__tresc"><p class="gl-mil__rok">{e(x["rok"])}</p><h3>{e(x["tytul"])}</h3><p>{e(x["opis"])}</p></div></li>'
            for x in mil)
        historia = f"""<section class="gl-historia" id="historia" aria-labelledby="gl-historia-h"><div class="kontener">
  <h2 class="gl-h2" id="gl-historia-h">Kamienie milowe</h2><ul class="gl-historia__lista" tabindex="0" aria-label="Kamienie milowe klubu (przewiń w bok)">{kk}</ul></div></section>"""

    # --- Opinie (tylko prawdziwe, ze zgodą) ---
    op = [x for x in getattr(C, "OPINIE_GLOWNA", []) if x.get("cytat") and x.get("zgoda")][:6]
    opinie = ""
    if op:
        oo = ""
        for x in op:
            av = (img(p, x.get("foto"), "", "gl-opinia__foto") if x.get("foto") and jest_plik(x.get("foto"))
                  else f'<span class="gl-opinia__inicjal" aria-hidden="true">{e(inicjaly(x["kto"])[:2])}</span>')
            oo += (f'<li><figure class="gl-opinia"><blockquote>„{e(x["cytat"])}”</blockquote>'
                   f'<figcaption>{av}<span><strong>{e(x["kto"])}</strong>{e(x.get("info", ""))}</span></figcaption></figure></li>')
        opinie = f"""<section class="gl-opinie" id="opinie" aria-labelledby="gl-opinie-h"><div class="kontener">
  <h2 class="gl-h2" id="gl-opinie-h">Rodzice i zawodniczki o klubie</h2><ul class="gl-opinie__lista" tabindex="0" aria-label="Opinie (przewiń w bok)">{oo}</ul></div></section>"""

    # --- Aktualności (maks. 3) ---
    nn = ""
    for n in list(newsy)[:3]:
        d = date.fromisoformat(n["data"])
        zdj = (img(p, n.get("zdjecie"), "", "gl-news__img") if n.get("zdjecie") and jest_plik(n.get("zdjecie"))
               else f'<span class="gl-news__herb" aria-hidden="true">{herb_klubu}</span>')
        nn += (f'<li><a class="gl-news" href="{p}aktualnosci/{e(n["adres"])}.html"><span class="gl-news__foto">{zdj}</span>'
               f'<span class="gl-news__tresc"><span class="gl-news__kat">{e(n["kategoria"])} · <time datetime="{d.isoformat()}">{d.strftime("%d.%m.%Y")}</time></span>'
               f'<h3>{e(n["tytul"])}</h3></span></a></li>')
    aktualnosci = f"""<section class="gl-aktualnosci" id="aktualnosci" aria-labelledby="gl-aktualnosci-h"><div class="kontener">
  <div class="gl-aktualnosci__glowa"><h2 id="gl-aktualnosci-h">Aktualności</h2>
    <a class="sekcja__link" href="{p}aktualnosci.html">Wszystkie aktualności</a></div>
  <ul class="gl-aktualnosci__lista">{nn}</ul></div></section>""" if nn else ""

    stopka = _gl_stopka(p)

    return f"""{glowa("Volley Kobyłka – 2. liga kobiet, Akademia Siatkówki i współpraca z firmami",
                 "Volley Kobyłka: Easy Wrap Volley w 2. lidze kobiet, Akademia Siatkówki dla dziewczynek z klas 3–6 (bezpłatny trening próbny) "
                 "i współpraca z firmami. Hala przy PSP nr 3, ul. Załuskiego 57.", p, wersja)}
<body class="strefa-glowna">
<a class="przeskocz" href="#tresc">Przejdź do treści</a>
{_sg_naglowek(p, menu, "akademia.html#zapisy", "Trening próbny")}
<main id="tresc">
<section class="gl-hero" aria-labelledby="gl-hero-h">
  {hero_foto}
  <div class="kontener gl-hero__tresc">
    <p class="gl-nad">{e(G.get("nad", ""))}</p>
    <h1 id="gl-hero-h">Volley <br>Kobyłka<span class="ukryte"> – Akademia Siatkówki dla dzieci i Easy Wrap Volley w 2. lidze kobiet</span></h1>
    <p class="gl-hero__opis">{e(G.get("opis", ""))}</p>
    <div class="gl-hero__przyciski">
      <a class="btn btn--zolty" href="{p}akademia.html#zapisy">Umów bezpłatny trening próbny</a>
      <a class="btn btn--bialy" href="#wspolpraca">Porozmawiajmy o współpracy</a>
      <a class="btn btn--obrys-jasny" href="{p}{START_DRUZYNY}">Poznaj drużynę</a>
    </div>
  </div>
</section>
{liczby}
{akademia}
{promocja}
{partnerzy_html}
{wspolpraca}
{liga_html}
{historia}
{opinie}
{aktualnosci}
</main>
{stopka}
</body>
</html>
"""


def strona_biznes(p, wersja, partnerzy="", formularz="", liczba_partnerow=0, liczba_zawodniczek=0, miejsce_w_tabeli=None,
                  mecz_partnera=None, formularz_pm=""):
    """biznes.html – strona „Volley & Biznes” dla firm: Hero → zasięgi → jak promujemy partnerów (8 form) → partnerzy
    (trzy piętra) → poziomy współpracy → formularz „Porozmawiajmy o współpracy”. Bez cen i pakietów; „ulga sponsoringowa” zostaje tylko jako nazwa przepisu w ramce informacyjnej.
    Liczby, których klub jeszcze nie podał (wydarzenia, kibice), się nie pokazują."""
    G = getattr(C, "STRONA_GLOWNA_C", None) or {}
    Z = getattr(C, "ZASIEGI", None) or {}
    foto = G.get("foto")
    hero_foto = img(p, foto, G.get("foto_alt", ""), "gl-hero__tlo", lazy=False) if foto else ""
    menu = [("akademia.html", "Akademia"), (START_DRUZYNY, "2 Liga"), ("#promocja", "Jak promujemy"),
            ("#partnerzy", "Partnerzy"), ("#kontakt", "Kontakt")]
    partnerow = (f'<strong>{liczba_partnerow} partnerów</strong>' if liczba_partnerow else "partnerzy")

    # --- Hero ---
    hero = f"""<section class="gl-hero gl-hero--biznes" aria-labelledby="bz-hero-h">
  {hero_foto}
  <div class="kontener gl-hero__tresc">
    <p class="gl-nad">Volley &amp; Biznes</p>
    <h1 id="bz-hero-h">Promuj firmę razem z Volley Kobyłka</h1>
    <p class="gl-hero__opis">Easy Wrap Volley Kobyłka gra w 2 lidze kobiet, a Akademia Siatkówki prowadzi dziewczynki z <span class="bez-lamania">klas 3–6</span>.
      Z klubem współpracuje już {partnerow}.</p>
    <div class="gl-hero__przyciski">
      <a class="btn btn--zolty" href="#wspolpraca" data-cel-akcji="hero">Porozmawiajmy o współpracy</a>
      <a class="gl-hero__link" href="#promocja">Zobacz, jak promujemy <span aria-hidden="true">↓</span></a>
    </div>
  </div>
</section>"""

    # --- Zasięgi (duża liczba + lista sprawdzonych faktów) ---
    fakty = []
    if Z.get("obserwujacy"):
        fakty.append(("Obserwujący na Facebooku i Instagramie", Z["obserwujacy"]))
    if liczba_partnerow:
        fakty.append(("Partnerzy klubu", str(liczba_partnerow)))
    if liczba_zawodniczek:
        fakty.append(("Zawodniczki w kadrze 2 ligi", str(liczba_zawodniczek)))
    if Z.get("wydarzenia"):
        fakty.append(("Wydarzenia w sezonie", str(Z["wydarzenia"])))
    if Z.get("kibice_srednio"):
        fakty.append(("Kibice na meczach (średnio)", str(Z["kibice_srednio"])))
    lista = "".join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in fakty)
    zasiegi = f"""<section class="gl-liczby" id="zasiegi" aria-labelledby="bz-zasiegi-h">
  <div class="kontener gl-liczby__siatka">
    <div><h2 class="gl-nad" id="bz-zasiegi-h">Nasze zasięgi</h2>
      {_gl_duza_liczba(Z)}<p class="gl-liczby__opis">{e(Z.get("lacznie_opis", ""))}</p>
      <p class="gl-liczby__kanaly">{e(Z.get("kanaly", ""))}</p></div>
    <div><dl class="gl-liczby__lista">{lista}</dl></div>
    <p class="gl-zrodlo gl-liczby__zrodlo">Źródło: {e(Z.get("zrodlo", ""))}, {e(Z.get("okres", ""))}. To wyświetlenia treści (Facebook i Instagram), nie liczba unikalnych osób.</p>
  </div>
</section>""" if Z.get("lacznie") else ""

    # --- Pasek zaufania: klikalne logo partnerów tuż pod pierwszym ekranem ---
    loga_pasek = ""
    for sp in C.SPONSORZY.values():
        w = img(p, sp.get("logo"), sp["nazwa"], "bz-pasek__logo")
        if not w:
            continue
        loga_pasek += (f'<a href="{e(sp["www"])}" target="_blank" rel="noopener" title="{e(sp["nazwa"])}">{w}</a>' if sp.get("www")
                       else f'<span title="{e(sp["nazwa"])}">{w}</span>')
    pasek_zaufania = (f'<section class="bz-pasek" id="partnerzy" aria-label="Partnerzy klubu"><div class="kontener"><p>Współpracują z nami</p>'
                      f'<div class="bz-pasek__loga">{loga_pasek}</div></div></section>') if loga_pasek else ""

    # --- Partner meczu (cena i korzyści; cel przycisku ze strony głównej) ---
    PM = getattr(C, "PARTNER_MECZU", None) or {}
    partner_meczu = ""
    if PM.get("korzysci"):
        lista_pm = "".join(f'<li><strong>{e(t)}</strong><span>{e(o)}</span></li>' for t, o in PM["korzysci"])
        cena_pm = (f'<p class="bz-pm__cena"><strong>{e(PM["cena"])}</strong> {e(PM.get("za", ""))}</p>' if PM.get("cena") else "")
        mp = opis_meczu_partnera(mecz_partnera)
        mecz_pm = (f'<p class="bz-pm__mecz"><span>Najbliższy mecz w Kobyłce</span><strong>{e(mp["dzien"])}, {e(mp["data"])}</strong>'
                   f'Easy Wrap Volley Kobyłka – {e(mp["nazwa"])}<br>Hala przy PSP nr 3, ul. Załuskiego 57</p>') if mp else ""
        wiadomosc_pm = (f'Chcemy zostać partnerem meczu z {mp["nazwa"]} ({mp["data"]}).' if mp
                        else "Chcemy zostać partnerem meczu domowego.")
        partner_meczu = f"""<section class="bz-pm" id="partner-meczu" aria-labelledby="bz-pm-h"><div class="kontener bz-pm__siatka">
  <div class="bz-pm__tekst"><p class="gl-nad gl-nad--ciemny">Partner meczu</p>
    <h2 class="gl-h2" id="bz-pm-h">Dołącz {"do lidera" if miejsce_w_tabeli == 1 else "do nas"} jako partner meczu</h2>
    <p class="bz-pm__wstep">Jeden mecz domowy Easy Wrap Volley Kobyłka w 2. lidze kobiet – prezentowany przez Twoją firmę.</p>
    <ul class="bz-pm__lista bz-pm__lista--telefon">{lista_pm}</ul>
    {cena_pm}
    {mecz_pm}
    <a class="btn btn--zolty" href="#partner-meczu-formularz" data-cel-akcji="partner-meczu" data-wiadomosc="{e(wiadomosc_pm)}">Zostań partnerem meczu →</a></div>
  <ul class="bz-pm__lista bz-pm__lista--komputer">{lista_pm}</ul>
  <div class="bz-pm__formularz" id="partner-meczu-formularz">
    <h3>Zgłoś się jako partner meczu</h3>
    <p>Zostaw kontakt – oddzwonimy i ustalimy szczegóły.</p>
    {formularz_pm}
  </div>
</div></section>"""

    # --- Dlaczego firmy współpracują: sześć dowodów, każdy z faktem sprawdzalnym w danych klubu ---
    n_form = len(getattr(C, "PROMOCJA", []))
    dowody = [
        ("Widoczność marki", "Twoje logo tam, gdzie patrzą kibice", f"{n_form} form" if n_form else "", "obecności marki: od strojów po stronę klubu"),
        ("Lokalny zasięg", "Kobyłka i okolice", Z.get("lacznie", "") if Z.get("lacznie") else "",
         "wyświetleń treści klubu w 12 miesięcy" if Z.get("lacznie") else ""),
        ("Społeczność", "Rodziny, które wracają na mecze", "2 liga + Akademia", "w jednej hali: drużyna kobiet i dziewczynki z klas 3–6"),
        ("Social media", "Profile, które żyją meczami", Z.get("obserwujacy", ""), "obserwujących na Facebooku i Instagramie" if Z.get("obserwujacy") else ""),
        ("Wydarzenia", "Dzień meczowy w Twojej wersji", "mecze domowe", "w hali przy PSP nr 3 w Kobyłce oraz nabór do Akademii"),
        ("Emocje sportowe", "Marka obok zwycięstw", f"{miejsce_w_tabeli}. miejsce" if miejsce_w_tabeli else "",
         "w tabeli 2 ligi kobiet (dane z tabeli rozgrywek)" if miejsce_w_tabeli else ""),
    ]
    karty_d = "".join(
        f'<li class="bz-dowod"><p class="bz-dowod__nad">{e(a)}</p><h3>{e(b)}</h3>'
        + (f'<p class="bz-dowod__liczba"><strong>{e(c)}</strong> <span>{e(d)}</span></p>' if c else (f'<p class="bz-dowod__liczba"><span>{e(d)}</span></p>' if d else ""))
        + '</li>' for a, b, c, d in dowody)
    dlaczego = f"""<section class="bz-dlaczego" id="dlaczego" aria-labelledby="bz-dlaczego-h"><div class="kontener">
  <p class="gl-nad gl-nad--ciemny">Co firma zyska?</p>
  <h2 class="gl-h2" id="bz-dlaczego-h">Dlaczego firmy współpracują z Volley Kobyłka</h2>
  <p class="bz-dlaczego__wstep">Zobaczą Cię. Zapamiętają Cię. Przyjdą do Ciebie.</p>
  <ul class="bz-dlaczego__siatka">{karty_d}</ul>
  <div class="gl-pasek-cta"><p>Opowiemy, co z tego da się wykorzystać w Państwa firmie.</p>
    <a class="btn btn--zolty" href="#wspolpraca" data-cel-akcji="po-dlaczego">Porozmawiajmy o współpracy</a></div>
</div></section>"""

    # --- Przykład współpracy (fakty z klubu; bez wymyślonych opinii) ---
    mvp = next((x for x in getattr(C, "PROMOCJA", []) if x.get("tytul") == "MVP meczu"), None)
    przyklad = ""
    if mvp and "fortisGO" in mvp.get("korzysc", ""):
        foto_m = img(p, mvp.get("foto"), mvp.get("alt", ""), "bz-przyklad__foto")
        przyklad = f"""<section class="bz-przyklad" id="przyklad" aria-labelledby="bz-przyklad-h"><div class="kontener bz-przyklad__siatka">
  <div class="bz-przyklad__obraz">{foto_m}</div>
  <div><p class="gl-nad gl-nad--ciemny">Przykład współpracy</p>
    <h2 class="gl-h2" id="bz-przyklad-h">Nagroda fortisGO MVP meczu</h2>
    <p>Partner nazywa nagrodę dla najlepszej zawodniczki meczu. Wręczamy ją w hali, a zdjęcie i post publikujemy po meczu.</p>
    <p class="bz-przyklad__liczby"><strong>14 publikacji</strong> i <strong>ponad 37 tys. wyświetleń</strong> w jednym sezonie.</p>
    <a class="btn btn--zolty" href="#wspolpraca" data-cel-akcji="po-przykladzie">Porozmawiajmy o współpracy</a></div>
</div></section>"""

    # --- Jak promujemy partnerów ---
    karty = _karty_promocji(p, pelne=True)
    n_kart = len(getattr(C, "PROMOCJA", []))
    promocja = f"""<section class="gl-promocja gl-promocja--pelna" id="promocja" aria-labelledby="bz-promocja-h">
  <div class="kontener">
    <p class="gl-nad gl-nad--ciemny">Dla firm</p>
    <h2 class="gl-h2" id="bz-promocja-h">Jak promujemy naszych partnerów</h2>
    <ul class="gl-promocja__lista" tabindex="0" aria-label="Formy promocji partnerów (przewiń w bok)" data-karty-lista>{karty}</ul>
    <p class="gl-promocja__wskaznik" data-karty-wskaznik data-liczba="{n_kart}" aria-live="polite"></p>
    <div class="gl-pasek-cta">
      <p>Dopasujemy formy promocji do celów Państwa firmy.</p>
      <a class="btn btn--zolty" href="#wspolpraca" data-cel-akcji="po-promocji">Porozmawiajmy o współpracy</a>
    </div>
  </div>
</section>""" if karty else ""

    # --- Partnerzy ---
    partnerzy_html = (f"""<section class="gl-partnerzy" id="partnerzy" aria-labelledby="bz-partnerzy-h"><div class="kontener">
  <h2 class="gl-h2" id="bz-partnerzy-h">Partnerzy</h2>{partnerzy}</div></section>""") if partnerzy else ""

    # --- Poziomy współpracy ---
    poziomy = ""
    for x in getattr(C, "POZIOMY_WSPOLPRACY", []):
        kor = "".join(f"<li>{e(t)}</li>" for t in x["korzysci"])
        dz = "".join(f"<li>{e(t)}</li>" for t in x["dzialania"])
        poziomy += (f'<li class="bz-poziom"><h3>{e(x["nazwa"])}</h3><p class="bz-poziom__dla">{e(x["dla"])}</p>'
                    f'<p class="bz-poziom__nad">Przykładowe korzyści</p><ul>{kor}</ul>'
                    f'<p class="bz-poziom__nad">Przykładowe działania</p><ul>{dz}</ul>'
                    + {"Partner Akademii": f'<a class="bz-poziom__link" href="{p}partner-akademii.html">Zostań partnerem Akademii →</a>',
                       "Partner Wydarzeń": '<a class="bz-poziom__link" href="#partner-meczu">Zobacz pakiet „Partner meczu” →</a>'}.get(x["nazwa"], "")
                    + '</li>')
    poziomy_html = f"""<section class="bz-poziomy" id="poziomy" aria-labelledby="bz-poziomy-h"><div class="kontener">
  <p class="gl-nad gl-nad--ciemny">Współpraca</p>
  <h2 class="gl-h2" id="bz-poziomy-h">Poziomy współpracy</h2>
  <p class="bz-poziomy__wstep">Poniżej przykładowe poziomy. Zakres i warunki współpracy ustalamy w rozmowie, a wymienione korzyści i działania mają charakter przykładowy.</p>
  <ul class="bz-poziomy__lista" tabindex="0" aria-label="Poziomy współpracy (przewiń w bok)">{poziomy}</ul>
</div></section>""" if poziomy else ""

    # --- Ulga sponsoringowa (CSR): ramka informacyjna, bez cen ---
    U = getattr(C, "ULGA_SPONSORINGOWA", None)
    ulga_html = (f'''<section class="bz-ulga-sekcja" id="ulga" aria-labelledby="bz-ulga-h"><div class="kontener">
  <div class="bz-ulga"><p class="bz-ulga__nad">CSR · ulga podatkowa</p><h3 id="bz-ulga-h">{e(U["tytul"])}</h3>
    <div class="bz-ulga__wzor"><span><strong>100%</strong>koszt uzyskania przychodu</span><b>+</b>
      <span><strong>50%</strong>dodatkowej ulgi</span><b>=</b><span class="bz-ulga__suma"><strong>150%</strong>kosztu w rozliczeniu</span></div>
    <p>{e(U["tekst"])}</p><p class="bz-ulga__uwaga">{e(U["zastrzezenie"])}</p></div>
</div></section>''') if U else ""

    # --- Formularz „Porozmawiajmy o współpracy” ---
    kroki = "".join(f'<li><strong>{e(a)}</strong><span>{e(b)}</span></li>' for a, b in getattr(C, "KROKI_WSPOLPRACY", []))
    tel = C.KLUB.get("telefon")
    tel_html = (f'<br>Telefon: <a href="tel:{tel_link(tel)}"><strong>{e(tel)}</strong></a>' if tel else "")
    wspolpraca = f"""<section class="gl-wspolpraca" id="wspolpraca" aria-labelledby="bz-wspolpraca-h">
  <div class="kontener gl-wspolpraca__siatka">
    <div><p class="gl-nad">Współpraca</p>
      <h2 id="bz-wspolpraca-h">Porozmawiajmy o współpracy</h2>
      <p class="gl-wspolpraca__opis">Opowiemy, jak możemy promować Państwa firmę i które formy współpracy pasują do Waszych celów. Bez zobowiązań.</p>
      <div class="gl-kroki"><p class="gl-kroki__tytul">Jak wygląda rozmowa</p><ol>{kroki}</ol></div>
      <p class="gl-wspolpraca__kontakt">Wolą Państwo napisać? <a href="mailto:{e(C.KLUB["email"])}"><strong>{e(C.KLUB["email"])}</strong></a>{tel_html}</p></div>
    <div>{formularz}</div>
  </div>
</section>"""

    lepki = ('<a class="lepki-cta" href="#wspolpraca" data-lepki-cta data-po="bz-hero-h" data-do="wspolpraca" hidden>'
             'Porozmawiajmy o współpracy</a>')

    return f"""{glowa("Volley & Biznes – sponsoring klubu siatkarskiego w Kobyłce",
                 "Sponsoring klubu siatkarskiego w Kobyłce: partner meczu Easy Wrap Volley (2. liga kobiet) i Akademii "
                 "Siatkówki. Zasięgi, formy promocji i formularz kontaktowy.", p, wersja)}
<body class="strefa-glowna strefa-biznes">
<a class="przeskocz" href="#tresc">Przejdź do treści</a>
{_sg_naglowek(p, menu, "#wspolpraca", "Porozmawiajmy o współpracy")}
<main id="tresc">
{hero}
{pasek_zaufania}
{partner_meczu}
{zasiegi}
{dlaczego}
{promocja}
{przyklad}
{poziomy_html}
{ulga_html}
{wspolpraca}
{lepki}
</main>
{_gl_stopka(p, pasek_biznes=False, kontakt_akademii=False)}
</body>
</html>
"""


# ---------------------------------------------------------------------
# Plakat najbliższego meczu (hero strony głównej)
# ---------------------------------------------------------------------
def postac_do_plakatu(m):
    """Wycięta zawodniczka na plakat meczu – co mecz inna (gdy mecz nie ma własnego zdjęcia)."""
    kandydatki = [z for z in C.KADRA if z["druzyna"] == "seniorki" and jest_plik(z.get("zdjecie"))]
    if not kandydatki:
        return None
    kandydatki.sort(key=lambda z: z["numer"])
    klucz = m["data"].toordinal() if m else date.today().toordinal()
    return kandydatki[klucz % len(kandydatki)]


def subskrypcja_kalendarza(p, druzyna):
    """Blok „Terminarz w telefonie”: subskrypcja kalendarza sezonu – mecze, godziny i wyniki aktualizują się same."""
    from urllib.parse import quote
    baza = C.KLUB["adres_strony"].rstrip("/") + "/"
    https = f"{baza}kalendarz/{druzyna}-caly-sezon.ics"
    webcal = "webcal://" + https.split("://", 1)[1]
    google = "https://calendar.google.com/calendar/r?cid=" + quote(https, safe="")  # adres https – Google pobiera go bez przekierowań
    outlook = ("https://outlook.live.com/calendar/0/addfromweb?url=" + quote(https, safe="") +
               "&name=" + quote("Easy Wrap Volley – mecze"))
    return f"""<div class="kal-sub" id="w-telefonie">
  <div class="kal-sub__tekst"><h3>Terminarz w telefonie</h3>
  <p>Dodaj raz – wszystkie mecze pojawią się w Twoim kalendarzu, a zmiany godzin i wyniki zaktualizują się same.</p></div>
  <details class="kal-sub__wiecej"><summary class="btn btn--zolty">Dodaj mecze do kalendarza</summary>
  <div class="kal-sub__przyciski">
    <a class="btn btn--zolty" href="{e(webcal)}">iPhone / iPad / Mac</a>
    <a class="btn btn--obrys" href="{e(google)}" target="_blank" rel="noopener">Google / Android</a>
    <a class="btn btn--obrys" href="{e(outlook)}" target="_blank" rel="noopener">Outlook</a>
    <button class="kal-sub__kopiuj" type="button" data-kopiuj="{e(https)}">Skopiuj adres kalendarza</button>
  </div>
  <p class="kal-sub__przypis">Android: przycisk otwiera Kalendarz Google – potwierdź „Dodaj”. Jeśli meczów nie widać w telefonie:
  w aplikacji Kalendarz Google ☰ → Ustawienia → „Easy Wrap Volley – mecze” → włącz „Synchronizacja”.</p>
  </details>
</div>"""


def karta_zaproszenia(z, klasa):
    """Karta „Zapraszam!” z numerem, imieniem i nazwiskiem zawodniczki ze zdjęcia na planszy meczu."""
    return (f'<div class="zapr {klasa}">'
            f'<span class="zapr__tytul">Zapraszam!</span>'
            f'<span class="zapr__nr"><small>#</small>{e(z["numer"])}</span>'
            f'<span class="zapr__osoba"><span class="zapr__imie">{e(z["imie"])}</span>'
            f'<span class="zapr__nazwisko">{e(z["nazwisko"])}</span></span></div>')


def hero(p, m):
    # 1) własne zdjęcie meczu ("zdjecie_plakatu") albo domyślne z ZDJECIA_NAGLOWKOW → zdjęcie w ramce
    foto = img(p, (m or {}).get("zdjecie_plakatu"), "", "hero__foto", lazy=False) \
        or img(p, C.ZDJECIA_NAGLOWKOW.get("plakat_meczu"), "", "hero__foto", lazy=False)
    klasy = ["hero"]
    zaproszenie = ""
    if foto:
        foto_html = f'<div class="hero__zdjecie hero__zdjecie--foto" aria-hidden="true">{foto}</div>'
        klasy.append("hero--z-foto")
    else:
        # 2) wycięta zawodniczka z kadry (co mecz inna) – bez numeru w tle (mylił się z datą meczu)
        z = postac_do_plakatu(m)
        if z:
            foto_html = (f'<div class="hero__postac" aria-hidden="true">'
                         f'<img class="hero__postac-img" src="{e(src_img(p, z["zdjecie"]))}" alt="" fetchpriority="high">'
                         f'{karta_zaproszenia(z, "zapr--foto")}</div>')
            # na telefonie ta sama karta stoi pod szczegółami meczu (zdjęcie nie zasłania jej ani przyciski)
            zaproszenie = karta_zaproszenia(z, "zapr--tel")
            klasy.append("hero--z-postacia")
        else:
            foto_html = ""

    if m is None:
        return f"""
<section class="{' '.join(klasy)}" id="hero">
  {foto_html}
  <div class="kontener"><div class="hero__tresc">
    <span class="hero__etykieta">{e(C.DRUZYNY['seniorki']['liga'])}</span>
    <h1 class="hero__tytul-sezon">Sezon<br>trwa</h1>
    <div class="hero__przyciski"><a class="btn btn--zolty" href="{p}terminarz.html">Terminarz i wyniki →</a></div>
  </div></div>
</section>"""

    gosp, gosc = m["strony"]
    wyjazd = not m["u_siebie"]
    if wyjazd:
        klasy.append("hero--wyjazd")
    d = m["data"]
    godzina = (f'<div class="hero__godzina"><strong>{e(m["godzina"])}</strong>godzina meczu</div>' if m.get("godzina")
               else '<div class="hero__godzina hero__godzina--brak"><strong>Godzina wkrótce</strong>ustala organizator</div>')
    miejsce = skrot_hali(m.get("hala")) or ("Hala do potwierdzenia" if wyjazd else C.HALA_DOMOWA["nazwa"])
    adres = m.get("adres") or ("" if wyjazd else C.HALA_DOMOWA["adres"])
    mapa = ("https://www.google.com/maps/search/?api=1&query=" + "+".join(adres.split())) if adres else None

    sponsor = ""
    s = C.SPONSORZY.get(m.get("sponsor_meczu") or "")
    if s:
        logo = img(p, s.get("logo"), s["nazwa"], "logo-sponsora__img", sizes="80px") or e(s["nazwa"])
        sponsor = f'<div class="hero__sponsor">Partner meczu <span class="logo-sponsora">{logo}</span></div>'

    # Jeden główny przycisk, reszta jako lżejsze linki
    przyciski = [f'<a class="btn btn--zolty" href="{p}kalendarz/{m["plik_ics"]}" download>Dodaj do kalendarza</a>']
    if m.get("transmisja"):
        przyciski.append(f'<a class="hero__link" href="{e(m["transmisja"])}" rel="noopener">Transmisja ↗</a>')
    if mapa:
        przyciski.append(f'<a class="hero__link" href="{e(mapa)}" rel="noopener">Dojazd ↗</a>')

    # W trakcie meczu (od godziny rozpoczęcia przez ok. 2,5 h) main.js pokazuje pasek „Na żywo”
    na_zywo_attr = na_zywo = ""
    if m.get("godzina"):
        na_zywo_attr = f' data-start="{d.isoformat()}T{e(m["godzina"])}"'
        guziki = []
        if C.KLUB.get("wyniki_na_zywo"):
            guziki.append(f'<a class="btn btn--zolty" href="{e(C.KLUB["wyniki_na_zywo"])}" target="_blank" rel="noopener">Wynik na żywo ↗</a>')
        na_zywo = (f'<div class="hero__na-zywo" hidden><span class="hero__kropka" aria-hidden="true"></span>'
                   f'<strong data-na-zywo-tekst>Mecz trwa</strong>{"".join(guziki)}</div>')
    druzyna_gosc = (f'<span class="hero__vs">vs</span><div class="hero__druzyna">{herb(p, gosc)}<span class="nazwa">{nazwa_druzyny(gosc)}</span></div>'
                    if gosc else "")
    return f"""
<section class="{' '.join(klasy)}" id="hero" aria-labelledby="hero-tytul"{na_zywo_attr}>
  {foto_html}
  <div class="kontener"><div class="hero__tresc">
    <div class="hero__gora"><span class="hero__etykieta">{'Mecz wyjazdowy' if wyjazd else 'Mecz u siebie'}</span>
    <span class="hero__liga">{e(m['liga'])}</span></div>
    <h1 class="ukryte">{e(C.KLUB['nazwa'])} – siatkówka kobiet w Kobyłce, {e(m['liga'])}</h1>
    <h2 class="ukryte" id="hero-tytul">Najbliższy mecz: {e(gosp['nazwa'])} – {e(gosc['nazwa'] if gosc else '')}, {e(data_pl(d))}</h2>
    <div class="hero__druzyny">
      <div class="hero__druzyna">{herb(p, gosp)}<span class="nazwa">{nazwa_druzyny(gosp)}</span></div>
      {druzyna_gosc}
    </div>
    <div class="hero__data">
      <span class="hero__dzien">{d.day}</span>
      <span class="hero__dzien-opis">{DNI[d.weekday()]} <span>{MIESIACE_DOP[d.month - 1]}</span></span>
    </div>
    <div class="hero__szczegoly">
      {godzina}
      <div class="hero__hala"><strong>{e(miejsce)}</strong>{e(adres)}{WSTEP_WOLNY_HTML if m["u_siebie"] and m["druzyna"] == "seniorki" and C.KLUB.get("wstep_wolny") else ''}</div>
    </div>
    {na_zywo}
    {zaproszenie}
    <div class="hero__przyciski">{''.join(przyciski)}</div>
    {sponsor}
  </div></div>
</section>"""


# ---------------------------------------------------------------------
# Zapowiedź meczu – plakat z FB/IG pokazywany przez kilka sekund
#   Domyślnie ukryty (hidden) – pokazuje go JavaScript, więc bez JS nic nie zasłania strony.
# ---------------------------------------------------------------------
def okienko_zyczen(p, k):
    """Nakładka z rolką z życzeniami (C.ZYCZENIA). O pokazaniu decyduje main.js (data wg czasu polskiego),
    film pobiera się dopiero po otwarciu nakładki."""
    if not k or not k.get("wlaczone") or not jest_plik(k.get("film")) or not jest_plik(k.get("okladka")):
        return ""
    if date.today().isoformat() > k["do"]:
        return ""
    okladka = src_img(p, k["okladka"])
    return f"""
<div class="zycz" data-zyczenia data-od="{e(k["od"])}" data-do="{e(k["do"])}" role="dialog" aria-modal="true" aria-label="{e(k["opis"])}" hidden>
  <div class="zycz__tlo" aria-hidden="true"></div>
  <div class="zycz__snieg" aria-hidden="true"></div>
  <div class="zycz__ramka">
    <video class="zycz__film" data-src="{src_img(p, k["film"])}" data-poster="{okladka}" playsinline preload="none" disablepictureinpicture aria-label="{e(k["opis"])}"></video>
    <button class="zycz__zamknij" type="button" data-zycz-zamknij aria-label="Zamknij życzenia"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
    <button class="zycz__start" type="button" data-zycz-start aria-label="Odtwórz życzenia" hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5l12 7-12 7z"/></svg></button>
    <button class="zycz__dzwiek" type="button" data-zycz-dzwiek hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path class="zycz__glosnik" d="M4 9.5v5h3.5L12 19V5L7.5 9.5z"/><path class="zycz__fale" d="M15.5 9a4 4 0 010 6M18 6.5a7.5 7.5 0 010 11"/><path class="zycz__skos" d="M16 9.5l5 5M21 9.5l-5 5"/></svg><span></span></button>
    <div class="zycz__pasek" aria-hidden="true"><span></span></div>
  </div>
</div>"""


def okienko_zapowiedzi(p, z, konfig, mecz):
    if not z or not jest_plik(z.get("plik")) or mecz is None:
        return ""
    gosp, gosc = mecz["strony"]
    opis = f"Zapowiedź meczu {gosp['krotko']} – {gosc['krotko'] if gosc else ''}, {data_pl(mecz['data'])}"
    zrodlo = ""
    if z.get("link"):
        serwis = "Instagramie" if "instagram" in z["link"] else "Facebooku"
        zrodlo = f'<a class="zapowiedz__zrodlo" href="{e(z["link"])}" rel="noopener">Zobacz post na {serwis}</a>'
    raz = "1" if konfig.get("raz_na_wizyte", True) else "0"
    return f"""
<div class="zapowiedz" data-zapowiedz data-sekundy="{int(konfig.get('sekundy', 3))}" data-klucz="{e(z.get('klucz'))}"
     data-raz="{raz}" role="dialog" aria-modal="true" aria-label="{e(opis)}" hidden>
  <div class="zapowiedz__ramka">
    <img class="zapowiedz__img" src="{p}img/{e(z['plik'])}" alt="{e(opis)}" decoding="async">
    <button class="zapowiedz__zamknij" type="button" data-zapowiedz-zamknij aria-label="Zamknij zapowiedź">×</button>
    <div class="zapowiedz__pasek" aria-hidden="true"><span></span></div>
    {zrodlo}
  </div>
</div>"""


# ---------------------------------------------------------------------
# Karta meczu – „plakat” z wielką datą
# ---------------------------------------------------------------------
def nazwa_druzyny(strona, tekst=None):
    """Nazwa drużyny jako link: nasza → Facebook (na telefonie main.js podmienia na Instagram),
    rywale → profil na Volleybox (jeśli jest w content.py)."""
    tekst = e(tekst if tekst is not None else strona["krotko"])
    if strona.get("nasza") and C.KLUB.get("facebook"):
        ig = f' data-telefon="{e(C.KLUB["instagram"])}"' if C.KLUB.get("instagram") else ""
        return (f'<a class="link-druzyny" href="{e(C.KLUB["facebook"])}"{ig} target="_blank" rel="noopener" '
                f'title="{e(C.KLUB["nazwa"])} na Facebooku / Instagramie (nowa karta)">{tekst}</a>')
    vb = strona.get("volleybox")
    if not vb:
        return tekst
    return (f'<a class="link-druzyny" href="{e(vb)}" target="_blank" rel="noopener" '
            f'title="{e(strona["nazwa"])} – profil na Volleybox (nowa karta)">{tekst}</a>')


def karta_meczu(p, m):
    gosp, gosc = m["strony"]
    d = m["data"]
    klasy = ["mecz"]
    if m["druzyna"] != "seniorki":
        klasy.append("mecz--inne")
        typ = C.DRUZYNY.get(m["druzyna"], {}).get("krotko", "")
    elif m["u_siebie"]:
        typ = "Mecz u siebie"
    else:
        klasy.append("mecz--wyjazd")
        typ = "Mecz wyjazdowy"

    if m.get("najblizszy"):
        klasy.append("mecz--najblizszy")
    if m.get("wynik"):
        etykieta = ('<span class="wynik-etykieta">Wygrana</span>' if m["wygrana"]
                    else '<span class="wynik-etykieta wynik-etykieta--p">Porażka</span>')
        a, b = m["wynik"].split(":")
    elif d < date.today():  # mecz już był, związek jeszcze nie podał wyniku
        etykieta = '<span class="wynik-etykieta wynik-etykieta--p">Wynik wkrótce</span>'
        a = b = ""
    else:
        etykieta = f'<span class="mecz__godz">{e(m["godzina"])}</span>' if m.get("godzina") else ""
        a = b = ""

    def wiersz(strona, punkty):
        return (f'<div class="mecz__para">{herb(p, strona)}<span>{nazwa_druzyny(strona)}</span>'
                f'{f"<b>{e(punkty)}</b>" if punkty != "" else ""}</div>')

    pary = wiersz(gosp, a) + (wiersz(gosc, b) if gosc else "")
    miejsce = skrot_hali(m.get("hala"))
    if m.get("adres") and not m["u_siebie"]:
        miejsce = (miejsce + " · " if miejsce else "") + m["adres"].split(",")[-1].strip()
    if not m.get("godzina") and not m.get("wynik") and d >= date.today():
        miejsce = "Godzina wkrótce" + (f" · {miejsce}" if miejsce else "")
    if m["u_siebie"] and m["druzyna"] == "seniorki" and not m.get("wynik") and d >= date.today() and C.KLUB.get("wstep_wolny"):
        miejsce = (miejsce + " · " if miejsce else "") + "Wstęp wolny"
    wstazka = '<div class="mecz__wstazka">Najbliższy mecz</div>' if m.get("najblizszy") else ""
    # Wygrany mecz: zdjęcie z posta o wygranej jako „znak wodny” w tle karty
    tlo = ""
    if m.get("wygrana") and jest_plik(m.get("zdjecie_wygranej")):
        klasy.append("mecz--z-tlem")
        tlo = f'<img class="mecz__tlo" src="{p}img/{e(m["zdjecie_wygranej"])}" alt="" aria-hidden="true" loading="lazy" decoding="async">'
    dodatki = ""
    if m.get("mvp"):
        dodatki += f'<div class="mecz__mvp">MVP: <strong>{link_zawodniczki(p, m["mvp"])}</strong></div>'
    if adres_meczu(m):
        dodatki += (f'<a class="mecz__link mecz__link--strona" href="{p}{adres_meczu(m)}">'
                    f'{"Wynik i szczegóły" if m.get("wynik") else "Zapowiedź meczu"} →</a>')
    if m.get("relacja"):
        dodatki += f'<a class="mecz__link" href="{p}aktualnosci/{e(m["relacja"])}.html">Relacja →</a>'
    if m.get("grafika_wyniku") and jest_plik(m["grafika_wyniku"]):
        dodatki += (f'<a class="mecz__link" href="{p}img/{e(m["grafika_wyniku"])}" target="_blank" '
                    f'download>Grafika wyniku ↓</a>')

    return f"""
<article class="{' '.join(klasy)}" data-druzyna="{e(m['druzyna'])}" data-miejsce="{'dom' if m['u_siebie'] else 'wyjazd'}" data-stan="{'rozegrany' if m.get('wynik') else 'nadchodzacy'}">
  {tlo}{wstazka}<div class="mecz__gora"><span class="mecz__typ">{e(typ)}</span>{etykieta}</div>
  <div class="mecz__data"><span class="dz">{DNI_KROTKO[d.weekday()]}</span><span class="nr">{d.day}</span><span class="ms">{MIES_KROTKO[d.month - 1]}</span>
    <time class="ukryte" datetime="{d.isoformat()}">{e(data_pl(d))}</time></div>
  <div class="mecz__pary">{pary}</div>
  <div class="mecz__dol">{sety_html(m)}<div class="mecz__miejsce">{e(miejsce)}</div>{dodatki}</div>
</article>"""


# ---------------------------------------------------------------------
# Karta zawodniczki – gigantyczny numer, zdjęcie albo inicjały
# ---------------------------------------------------------------------
def odpowiedzi(z):
    """Wypełnione odpowiedzi zawodniczki na pytania „Poznaj nas”."""
    return [o for o in (getattr(C, "POZNAJ", {}) or {}).get(f"{z['imie']} {z['nazwisko']}", []) if str(o).strip()]


def ma_odpowiedzi(z):
    return len(odpowiedzi(z)) >= 3


def adres_profilu(z):
    """Ścieżka strony profilu zawodniczki (każda zawodniczka pierwszej drużyny ma swoją stronę)."""
    if z.get("druzyna") != "seniorki":
        return None
    import unicodedata
    t = unicodedata.normalize("NFKD", f"{z['imie']}-{z['nazwisko']}".replace("ł", "l").replace("Ł", "L"))
    t = "".join(ch for ch in t if not unicodedata.combining(ch)).lower()
    return "zawodniczki/" + re.sub(r"[^a-z0-9]+", "-", t).strip("-") + ".html"


def karta_zawodniczki(p, z):
    zdjecie = img(p, z.get("zdjecie"), f"{z['imie']} {z['nazwisko']} – {z['pozycja'].lower()}, {C.KLUB['nazwa']}", "zawodniczka__foto",
                  sizes="(max-width: 599px) 62vw, (max-width: 1023px) 34vw, 290px")
    if not zdjecie:  # NIGDY szara sylwetka – inicjały w barwach klubu
        zdjecie = f'<span class="zawodniczka__inicjaly" aria-hidden="true">{e(z["imie"][0] + z["nazwisko"][0])}</span>'
    szczegoly = []
    if z.get("w_klubie_od"):
        szczegoly.append(("W klubie od", z["w_klubie_od"]))
    if z.get("urodzona"):
        szczegoly.append(("Urodzona", date.fromisoformat(z["urodzona"]).strftime("%d.%m.%Y")))
    if z.get("wzrost"):
        szczegoly.append(("Wzrost", f"{z['wzrost']} cm"))
    if z.get("u_nas"):
        szczegoly.append(("Sezony w Kobyłce", z["u_nas"]))
    if z.get("zasieg"):
        szczegoly.append(("Zasięg w ataku", f"{z['zasieg']} cm"))
    dl = "".join(f"<dt>{e(a)}</dt><dd>{e(b)}</dd>" for a, b in szczegoly)
    if z.get("kluby"):
        dl += ('<dt class="zawodniczka__kluby-tyt">Poprzednie kluby</dt><dd class="zawodniczka__kluby"><ul>'
               + "".join(f"<li><span>{e(s)}</span>{e(k)}</li>" for s, k in z["kluby"]) + "</ul></dd>")
    wiecej = f'<div class="zawodniczka__wiecej"><div><dl>{dl}</dl></div></div>' if dl else ""
    kapitan = ' <span class="kapitan" title="Kapitan">C</span>' if z.get("kapitan") else ""
    return f"""
<article class="zawodniczka{'' if dl else ' zawodniczka--statyczna'}"{' tabindex="0"' if dl else ''} data-pozycja="{e(z['pozycja'])}">
  <span class="zawodniczka__numer" aria-hidden="true">{e(z['numer'])}</span>
  {zdjecie}
  <div class="zawodniczka__opis">
    <span class="zawodniczka__poz">{e(z['pozycja'])} · #{e(z['numer'])}{kapitan}</span>
    <h3><span>{e(z['imie'])}</span>{e(z['nazwisko'])}</h3>
    {wiecej}
    {f'<a class="zawodniczka__poznaj" href="{p}{adres_profilu(z)}">{"Poznaj mnie" if ma_odpowiedzi(z) else "Profil"} →</a>' if adres_profilu(z) else ''}
  </div>
</article>"""


# ---------------------------------------------------------------------
# Tabela ligowa
# ---------------------------------------------------------------------
def kropki_formy(forma, opis_druzyny=None):
    """Forma: kropki W/P (najstarszy mecz po lewej, najnowszy po prawej) z opisem po najechaniu."""
    if not forma:
        return ""
    kropki = []
    for f in forma:
        rywal = opis_druzyny(f["rywal"])["krotko"] if opis_druzyny else f["rywal"]
        opis = f'{"Wygrana" if f["w"] else "Porażka"} {f["wynik"]} z {rywal}, {f["data"][8:10]}.{f["data"][5:7]}'
        # Opis tylko w atrybutach (dymek po najechaniu + czytnik ekranu) – nie jako tekst strony dla Google
        kropki.append(f'<span class="forma__k forma__k--{"w" if f["w"] else "p"}" role="img" '
                      f'title="{e(opis)}" aria-label="{e(opis)}"></span>')
    return f'<span class="forma" role="group" aria-label="Forma: ostatnie mecze">{"".join(kropki)}</span>'


def tabela_html(p, wiersze, opis_druzyny, podpis, forma=None):
    if not wiersze:
        return '<p class="pusto">Tabela pojawi się po pierwszej kolejce.</p>'
    tr = []
    for w in wiersze:
        d = opis_druzyny(w["nazwa"])
        f = kropki_formy(forma(w["nazwa"]), opis_druzyny) if forma else ""
        tr.append(
            f'<tr{" class=nasz" if w["nasz"] else ""}><td>{w["lp"]}</td>'
            f'<td><span class="tabela__druzyna">{herb(p, d, "tabela__herb")}{nazwa_druzyny(d)}</span></td>'
            f'<td>{w["mecze"]}</td><td class="ukryj-mobile">{w["zwyciestwa"]}</td>'
            f'<td class="ukryj-mobile">{w["sety_plus"]}:{w["sety_minus"]}</td>'
            + (f'<td class="tabela__forma">{f}</td>' if forma else "") +
            f'<td class="pkt">{w["pkt"]}</td></tr>')
    th_forma = '<th scope="col" class="tabela__forma" title="Ostatnie mecze – od najstarszego">Forma</th>' if forma else ""
    return f"""
<div class="tabela-ramka"><table class="tabela{' tabela--forma' if forma else ''}">
  <caption class="ukryte">{e(podpis)}</caption>
  <thead><tr><th scope="col">#</th><th scope="col">Drużyna</th><th scope="col" title="Mecze">M</th>
  <th scope="col" class="ukryj-mobile" title="Zwycięstwa">Zw</th><th scope="col" class="ukryj-mobile">Sety</th>{th_forma}<th scope="col">Pkt</th></tr></thead>
  <tbody>{''.join(tr)}</tbody>
</table></div>"""


# ---------------------------------------------------------------------
# Karta aktualności
# ---------------------------------------------------------------------
def karta_newsa(p, n, duza=False, folder="aktualnosci", herb="herby/easy-wrap-volley.webp"):
    d = date.fromisoformat(n["data"])
    foto = img(p, n.get("zdjecie"), n["tytul"], "news__img")
    if not foto:  # brak zdjęcia: herb klubu + kategoria zamiast pustego pola
        foto = (f'<img class="news__herb" src="{p}img/{herb}" alt="" aria-hidden="true" loading="lazy">'
                f'<span class="news__znak" aria-hidden="true">{e(n["kategoria"])}</span>')
    return f"""
<a class="news{' news--duzy' if duza else ''}{'' if n.get('zdjecie') and jest_plik(n.get('zdjecie')) else ' news--bez-foto'}" href="{p}{folder}/{e(n['adres'])}.html">
  <span class="news__foto foto-{sum(map(ord, n['adres'])) % 4}">{foto}</span>
  <div class="news__tresc"><span class="news__kat">{e(n['kategoria'])}<time datetime="{d.isoformat()}">{d.strftime('%d.%m.%Y')}</time></span>
  <h3>{e(n['tytul'])}</h3>{f"<p>{e(n['zajawka'])}</p>" if duza and n.get('zajawka') else ''}</div>
</a>"""


def akapity_fb(tekst):
    """Opis posta z FB → akapity z zachowanym podziałem linii i klikalnymi linkami."""
    import re as _re
    wynik = ""
    for czesc in [c.strip() for c in str(tekst or "").strip().split("\n\n") if c.strip()]:
        linie = "<br>".join(e(l.strip()) for l in czesc.split("\n") if l.strip())
        linie = _re.sub(r"(https?://[^\s<]+)", r'<a href="\1" rel="noopener" target="_blank">\1</a>', linie)
        wynik += f"<p>{linie}</p>"
    return wynik


def przycisk_fb(n):
    """Link do oryginalnego posta (tylko link – Facebook nie ładuje się na naszej stronie)."""
    if not n.get("link_fb"):
        return ""
    return (f'<p class="artykul__fb"><a class="btn btn--fb" href="{e(n["link_fb"])}" rel="noopener" target="_blank">'
            f'Zobacz post na Facebooku ↗</a></p>')


def akapity(tekst):
    """Zwykły tekst z content.py → akapity HTML (pusta linia = nowy akapit)."""
    czesci = [c.strip() for c in str(tekst or "").strip().split("\n\n") if c.strip()]
    return "".join(f"<p>{e(' '.join(c.split()))}</p>" for c in czesci)


# ---------------------------------------------------------------------
# „Przed meczem” – pod plakatem najbliższego meczu: miejsca w tabeli,
# forma obu drużyn i wcześniejsze mecze tych drużyn w tym sezonie
# ---------------------------------------------------------------------
def przed_meczem(p, m, wiersz_gosp, wiersz_gosc, forma_gosp, forma_gosc, bezposrednie, opis_druzyny):
    gosp, gosc = m["strony"]
    if not gosc or not (wiersz_gosp and wiersz_gosc):
        return ""

    def kolumna(strona, w, forma):
        wygrane = sum(1 for f in forma if f["w"])
        seria = ""
        if forma:
            ost = forma[-1]["w"]
            n = 0
            for f in reversed(forma):
                if f["w"] != ost:
                    break
                n += 1
            if n >= 2:
                seria = f'<span class="przed__seria">{n} {"wygrane" if ost else "porażki"} z rzędu</span>' if n < 5 else \
                        f'<span class="przed__seria">{n} {"wygranych" if ost else "porażek"} z rzędu</span>'
        return f"""<div class="przed__druzyna{' przed__druzyna--nasza' if strona.get('nasza') else ''}">
      {herb(p, strona, "przed__herb")}
      <div><strong class="przed__nazwa">{e(strona['krotko'])}</strong>
      <span class="przed__miejsce"><b>{w['lp']}.</b> miejsce · {w['pkt']} pkt · sety {w['sety_plus']}:{w['sety_minus']}</span>
      <span class="przed__forma">{kropki_formy(forma, opis_druzyny)}<span>{wygrane} z {len(forma)} ostatnich wygranych</span></span>
      {seria}</div>
    </div>"""

    if bezposrednie:
        mecze = "".join(
            f'<li><time>{b["data"][8:10]}.{b["data"][5:7]}</time> {e(opis_druzyny(b["gospodarz"])["krotko"])} – '
            f'{e(opis_druzyny(b["gosc"])["krotko"])} <b>{e(b["wynik"])}</b></li>' for b in bezposrednie)
        h2h = f'<div class="przed__h2h"><span>W tym sezonie</span><ul>{mecze}</ul></div>'
    else:
        h2h = '<div class="przed__h2h"><span>W tym sezonie</span><p>Pierwszy mecz tych drużyn</p></div>'
    return f"""
<section class="przed" aria-labelledby="przed-tytul">
  <div class="kontener"><div class="przed__karta pojaw">
    <h2 class="przed__tytul" id="przed-tytul">Przed meczem</h2>
    <div class="przed__pary">{kolumna(gosp, wiersz_gosp, forma_gosp)}<span class="przed__vs" aria-hidden="true">vs</span>{kolumna(gosc, wiersz_gosc, forma_gosc)}</div>
    {h2h}
  </div></div>
</section>"""


# ---------------------------------------------------------------------
# POZYCJONOWANIE – adresy stron meczów, linki do profili, FAQ, tekst lokalny
# ---------------------------------------------------------------------
def adres_meczu(m):
    """Stała strona meczu pierwszej drużyny: mecze/RRRR-MM-DD-rywal.html (adres nie zmienia się po meczu)."""
    if m.get("druzyna") != "seniorki":
        return None
    gosp, gosc = m["strony"]
    rywal = gosc if gosp.get("nasza") else gosp
    if not rywal:
        return None
    import zrodla
    return f"mecze/{m['data'].isoformat()}-{zrodla.slug(rywal['krotko'])[:40]}.html"


def zawodniczka_po_nazwisku(tekst):
    t = (tekst or "").strip().lower()
    for z in C.KADRA:
        if z.get("druzyna") == "seniorki" and f"{z['imie']} {z['nazwisko']}".lower() == t:
            return z
    return None


def link_zawodniczki(p, nazwa):
    z = zawodniczka_po_nazwisku(nazwa)
    if z and adres_profilu(z):
        return f'<a href="{p}{adres_profilu(z)}">{e(nazwa)}</a>'
    return e(nazwa)


def podlinkuj_zawodniczki(p, html):
    """W treści newsa imię i nazwisko zawodniczki staje się linkiem do jej profilu (pierwsze wystąpienie)."""
    import re as _re
    for z in C.KADRA:
        if z.get("druzyna") != "seniorki" or not adres_profilu(z):
            continue
        rdzen = lambda w: _re.escape(w[:-1] if len(w) > 4 else w) + r"\w{0,4}"     # też odmiana: „Adrianny Sitarskiej”
        wzor = _re.compile(r"(?<![\w/=\"])(" + rdzen(z["imie"]) + r"\s+" + rdzen(z["nazwisko"]) + r")(?!\w)(?![^<]*</a>)", _re.I)
        html = wzor.sub(lambda m_: f'<a href="{p}{adres_profilu(z)}">{m_.group(1)}</a>', html, count=1)
    return html


def faq_html(pytania, tytul_a="Najczęstsze", tytul_b="pytania", klasa="", widoczne=None):
    """widoczne=N: pierwsze N pytań od razu, reszta zwinięta pod „Więcej pytań” (krótsza strona, treść dalej dla Google)."""
    if not pytania:
        return ""
    poz = lambda lista: "".join(f'<details class="faq__poz"><summary>{e(q)}</summary><div class="faq__odp">{a}</div></details>'
                                for q, a in lista)
    if widoczne and len(pytania) > widoczne + 2:
        pozycje = (poz(pytania[:widoczne]) + f'<details class="faq__wiecej"><summary>Więcej pytań ({len(pytania) - widoczne})</summary>'
                   f'<div class="faq__lista">{poz(pytania[widoczne:])}</div></details>')
    else:
        pozycje = poz(pytania)
    return f"""
<section class="sekcja faq {klasa}" aria-labelledby="faq-tytul"><div class="kontener">
  <h2 class="sekcja__tytul" id="faq-tytul">{e(tytul_a)} <span>{e(tytul_b)}</span></h2>
  <div class="faq__lista">{pozycje}</div>
</div></section>"""


def faq_ld(pytania):
    import re as _re
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": _re.sub(r"<[^>]+>", "", a).strip()}}
                           for q, a in pytania]}


def baner_akademii(p, plik=""):
    """Baner Akademii na stronach drużyny seniorek: od emocji meczowych do zapisu córki."""
    A = C.AKADEMIA
    if plik == START_DRUZYNY:
        return f"""
<section class="ak-baner ak-baner--druzyna" id="akademia" aria-labelledby="ak-baner-tytul">
  <div class="kontener ak-baner__wnetrze">
    <div>
      <p class="ak-baner__nad">Akademia Siatkówki Volley</p>
      <h2 class="ak-baner__tytul" id="ak-baner-tytul">Dziś pierwszy trening.<br>Za kilka lat walka o punkty w 2. lidze.</h2>
      <p class="ak-baner__tekst">Ta sama hala. Inna liga. Akademia uczy dziewczynki z klas 3–6 we wtorki i czwartki o 16:15, w hali przy PSP nr 3 w Kobyłce.
      Zajęcia prowadzi Natalia Bielińska, rozgrywająca Easy Wrap Volley Kobyłka.</p>
    </div>
    <div class="ak-baner__akcje">
      <a class="btn btn--zolty" href="{p}akademia.html#zapisy">Umów bezpłatny trening próbny →</a>
      <a class="ak-baner__link" href="{p}akademia.html">Zobacz Akademię</a>
    </div>
  </div>
</section>"""
    trenerka = "natalia-bielinska" in plik
    tytul = ("Natalia prowadzi zajęcia Akademii" if trenerka
             else "Każda z nich zaczynała od pierwszego treningu")
    tekst = ("Na co dzień rozgrywa w naszej drużynie, a w Akademii Siatkówki Volley uczy siatkówki dziewczynki z klas 3–6. "
             if trenerka else
             "Akademia Siatkówki Volley uczy siatkówki dziewczynki z klas 3–6. Zajęcia prowadzi Natalia Bielińska, "
             "rozgrywająca Easy Wrap Volley Kobyłka. ")
    tekst += "Treningi we wtorki i czwartki o 16:15 w hali przy PSP nr 3 w Kobyłce."
    return f"""
<section class="ak-baner" aria-labelledby="ak-baner-tytul">
  <div class="kontener ak-baner__wnetrze">
    <div>
      <p class="ak-baner__nad">Akademia Siatkówki Volley</p>
      <h2 class="ak-baner__tytul" id="ak-baner-tytul">{e(tytul)}</h2>
      <p class="ak-baner__tekst">{e(tekst)}</p>
    </div>
    <div class="ak-baner__akcje">
      <a class="btn btn--zolty" href="{p}akademia.html#zapisy">Trening próbny gratis – zapisz córkę →</a>
      <a class="ak-baner__link" href="{p}akademia.html">Cennik i plan treningów</a>
    </div>
  </div>
</section>"""


TEKST_LOKALNY = ("Siatkówka kobiet i treningi siatkówki dla dzieci w Kobyłce (powiat wołomiński) – "
                 "blisko Wołomina, Marek, Zielonki, Radzymina i Warszawy.")


def przyjaciele_html():
    """Linki do lokalnych organizacji z Kobyłki (content.PRZYJACIELE) – do stopki."""
    lista = getattr(C, "PRZYJACIELE", [])
    if not lista:
        return ""
    linki = " · ".join(f'<a href="{e(x["www"])}" target="_blank" rel="noopener">{e(x["nazwa"])}</a>' for x in lista)
    return f'<p class="stopka__przyjaciele">Zobacz też w Kobyłce: {linki}</p>'


def tel_link(numer):
    """„501 458 966” → „+48501458966” (link tel: działa też z zagranicznej karty SIM)."""
    cyfry = "".join(ch for ch in str(numer) if ch.isdigit() or ch == "+")
    return "+48" + cyfry if len(cyfry) == 9 else cyfry


def oczysc_post_akademii(html):
    _re = re
    """Z artykułu Akademii (post z FB) usuwa stopkę posta (zaproszenie, zapisy, pytania, hashtagi)
    – zastępuje ją ramka zapisów na stronie – i wyciąga „Źródło: …” do osobnej ramki. Zwraca (html, źródło)."""
    akapity = _re.findall(r"<p>.*?</p>", html, _re.S)
    zostaw, zrodlo = [], ""
    for a in akapity:
        tekst = _re.sub(r"<[^>]+>", "", a).strip()
        if tekst.startswith("🏐 Akademia Siatkówki Volley zaprasza") or tekst.startswith("#"):
            continue
        if tekst.startswith("Źródło:"):
            zrodlo = a[3:-4].replace("Źródło:", "", 1).strip()
            continue
        zostaw.append(a)
    if not akapity:
        return html, ""
    return "".join(zostaw), zrodlo


# Przycisk „Zainstaluj aplikację” w stopce – pokazuje go main.js tylko tam, gdzie instalacja jest możliwa
APLIKACJA_HTML = (
    '<div class="aplikacja" data-aplikacja hidden>'
    '<svg viewBox="0 0 24 24" width="30" height="30" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" '
    'stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="2.5" width="12" height="19" rx="2.5"/><path d="M12 7v7m-3-3 3 3 3-3M10 18.5h4"/></svg>'
    '<div><strong>Volley Kobyłka w telefonie</strong><span>Mecze, wyniki i tabela jednym dotknięciem – także bez internetu.</span></div>'
    '<button type="button" class="aplikacja__btn" data-instaluj>Zainstaluj aplikację</button></div>'
)


# ---------------------------------------------------------------------
# Strona drużyny (P4): hero z nazwą drużyny, pasek meczu, ścieżka, sezon
# ---------------------------------------------------------------------
def pasek_meczu(p, m):
    """Pasek pod hero: najbliższy mecz – kiedy, kto z kim, gdzie i dwa przyciski. Gospodarz zawsze pierwszy."""
    if not m:
        return ""
    gosp, gosc = m["strony"]
    d = m["data"]
    kiedy = f'{DNI[d.weekday()]}, {data_pl(d, False)}' + (f' · {m["godzina"]}' if m.get("godzina") else "")
    miejsce = skrot_hali(m.get("hala")) or ("" if not m["u_siebie"] else C.HALA_DOMOWA["nazwa"])
    adres = m.get("adres") or ("" if not m["u_siebie"] else C.HALA_DOMOWA["adres"])
    gdzie = " · ".join(x for x in [miejsce, adres if not m["u_siebie"] else ""] if x)
    mapa = ("https://www.google.com/maps/search/?api=1&query=" + "+".join(adres.split())) if adres else None
    linki = ""
    if mapa:
        linki += f'<a class="dh-mecz__btn" href="{e(mapa)}" rel="noopener" target="_blank">Dojazd ↗</a>'
    if C.KLUB.get("wyniki_na_zywo"):
        linki += (f'<a class="dh-mecz__btn dh-mecz__btn--glowny" href="{e(C.KLUB["wyniki_na_zywo"])}" target="_blank" '
                  f'rel="noopener">Wynik na żywo ↗</a>')
    druzyna = lambda t: (f'<span class="dh-mecz__druzyna" title="{e(t["nazwa"])}">{herb(p, t, "dh-mecz__herb")}'
                         f'<strong>{e(t.get("krotko") or t["nazwa"])}</strong></span>') if t else ""
    return f"""
<div class="dh-mecz" aria-label="Najbliższy mecz"><div class="kontener dh-mecz__wnetrze">
  <div class="dh-mecz__kiedy">
    <span class="dh-mecz__etykieta">Najbliższy mecz<span class="dh-mecz__znacznik{' dh-mecz__znacznik--dom' if m['u_siebie'] else ''}">{'U siebie' if m['u_siebie'] else 'Wyjazd'}</span></span>
    <strong class="dh-mecz__data">{e(kiedy)}</strong>
  </div>
  <div class="dh-mecz__mecz">
    <span class="dh-mecz__druzyny">{druzyna(gosp)}<span class="dh-mecz__vs" aria-label="przeciwko">–</span>{druzyna(gosc)}</span>
    {f'<span class="dh-mecz__miejsce">{e(gdzie)}</span>' if gdzie else ''}
  </div>
  {f'<div class="dh-mecz__linki">{linki}</div>' if linki else ''}
</div></div>"""


def hero_druzyny(p, m):
    foto = img(p, "strona-glowna/hala-trening.webp", "", "dh__foto", lazy=False)
    return f"""
<section class="dh" id="hero" aria-labelledby="hero-tytul">
  <div class="dh__tlo" aria-hidden="true">{foto}</div>
  <div class="kontener dh__tresc">
    <span class="dh__etykieta">{e(C.DRUZYNY['seniorki']['liga'])} · sezon 2026/27</span>
    <h1 class="dh__tytul" id="hero-tytul">Easy Wrap<br>Volley Kobyłka</h1>
    <p class="dh__opis">Siatkarki z Kobyłki. Od pierwszego treningu do 2. ligi.</p>
    <div class="dh__cta"><a class="btn btn--zolty" href="#sklad">Poznaj drużynę</a></div>
  </div>
</section>
{pasek_meczu(p, m)}"""


def sciezka_druzyny(p, kadra, wiersz):
    """Od Akademii do 2. ligi: tylko kroki, które klub potwierdził danymi (kroki 3–5 czekają na opis od klubu)."""
    A = C.AKADEMIA
    tr = (A.get("trenerzy") or [{}])[0]
    krok2 = ("Odbicia, ustawienia i pierwsze gry z trenerką, która sama gra w 2. lidze."
             if tr.get("imie") else "Odbicia, ustawienia i pierwsze gry w grupie dziewcząt z klas 3–6.")
    k6 = f"{e(C.KLUB['nazwa'])}: {len(kadra)} zawodniczek"
    if wiersz:
        k6 += f", obecnie {wiersz['lp']}. miejsce w tabeli"
    kroki = [("Pierwszy trening", "Bezpłatny trening próbny we wtorek lub czwartek o 16:15."),
             ("Nauka podstaw", krok2),
             ("2. liga kobiet", k6 + ".")]
    html = "".join(f'<li class="sc__krok{" sc__krok--cel" if i == len(kroki) else ""}"><span class="sc__nr">{i:02d}</span>'
                   f'<h3>{t}</h3><p>{o}</p></li>' for i, (t, o) in enumerate(kroki, 1))
    portrety = "".join(
        f'<li>{img(p, z["zdjecie"], z["imie"] + " " + z["nazwisko"], "sc__portret", sizes="74px")}</li>'
        for z in kadra if jest_plik(z.get("zdjecie")))
    return f"""
<section class="sekcja sc" id="sciezka" aria-labelledby="sciezka-tytul">
  <div class="kontener">
    <p class="sc__nad">Od Akademii do 2. ligi</p>
    <h2 class="sc__tytul" id="sciezka-tytul">Od pierwszego treningu do 2. ligi</h2>
    <ol class="sc__lista">{html}</ol>
    {f'<div class="sc__dzis"><p>Tu grają dziś</p><ul class="sc__portrety">{portrety}</ul></div>' if portrety else ''}
    <a class="btn btn--zolty sc__cta" href="{p}akademia.html#zapisy">Zacznij od pierwszego treningu →</a>
  </div>
</section>"""


def opis_meczu_partnera(m):
    """Najbliższy mecz w Kobyłce do przycisku „partner meczu”: („MOS Wola AZS”, „12 grudnia”, „Sobota”, pełna nazwa)."""
    if not m:
        return None
    rywal = m["strony"][1]
    return {"krotko": rywal.get("krotko") or rywal["nazwa"], "nazwa": rywal["nazwa"],
            "data": data_pl(m["data"], z_rokiem=False), "dzien": DNI[m["data"].weekday()]}


def strona_podstawowa(p, wersja, mecz_partnera=None, lider=False):
    """volleykobylka.pl – podstawowy układ: dwa pola (Easy Wrap Volley – 2. liga | Akademia Siatkówki Volley),
    przycisk zapisu na trening próbny w Akademii i przycisk „partner meczu” na środku."""
    A = C.AKADEMIA
    logo_ak = (f'<img class="wybor__logo wybor__logo--okragle" src="{p}img/{e(A["logo"])}" alt="" width="220" height="220">'
               if jest_plik(A.get("logo")) else "")
    logo_dr = (f'<img class="wybor__logo" src="{p}img/{e(C.KLUB["herb"])}" alt="" height="220">'
               if jest_plik(C.KLUB["herb"]) else herb_nasz_svg("wybor__logo"))
    rok = date.today().year
    mp = opis_meczu_partnera(mecz_partnera)
    kogo = "do lidera" if lider else "do nas"
    tekst_partnera = (f'<span class="wybor__partner-glowny">Dołącz {kogo} jako partner meczu →</span>'
                      + (f'<span class="wybor__partner-mecz">z {e(mp["krotko"])} · {e(mp["dzien"].lower())}, {e(mp["data"])}</span>' if mp else ""))
    witryna = json.dumps({"@context": "https://schema.org", "@type": "WebSite", "name": "Volley Kobyłka",
                          "alternateName": ["KS Volley Kobyłka", C.KLUB["nazwa_prawna"], "Easy Wrap Volley Kobyłka"],
                          "url": C.KLUB["adres_strony"].rstrip("/") + "/", "inLanguage": "pl-PL"}, ensure_ascii=False)
    return f"""{glowa("Volley Kobyłka – 2. liga kobiet i Akademia Siatkówki dla dzieci",
                 "Volley Kobyłka: Easy Wrap Volley w 2. lidze kobiet i Akademia Siatkówki dla dziewczynek z klas 3–6 "
                 "– bezpłatny trening próbny. Hala przy PSP nr 3 w Kobyłce.", p, wersja)}
<body class="strefa-wybor">
<script type="application/ld+json">{witryna}</script>
<a class="przeskocz" href="#tresc">Przejdź do treści</a>
<main class="wybor wybor--podstawowa" id="tresc">
  <h1 class="ukryte">Volley Kobyłka – Easy Wrap Volley w 2. lidze kobiet i Akademia Siatkówki Volley</h1>
  <div class="wybor__pole wybor__pole--druzyna">
    {logo_dr}
    <a class="wybor__link" href="{p}{START_DRUZYNY}"><span class="wybor__nazwa">Easy Wrap Volley<small>Kobyłka</small></span></a>
    <span class="wybor__opis">2. liga siatkówki kobiet</span>
    <span class="wybor__przyciski">
      <a class="wybor__partner" href="{p}biznes.html#partner-meczu" data-cel-akcji="glowna-partner-meczu">{tekst_partnera}</a>
      <a class="wybor__drugi" href="{p}{START_DRUZYNY}" data-cel-akcji="glowna-druzyna">Mecze i drużyna →</a>
    </span>
  </div>
  <div class="wybor__pole wybor__pole--akademia">
    {logo_ak}
    <a class="wybor__link" href="{p}akademia.html"><span class="wybor__nazwa">Akademia Siatkówki<small>Volley</small></span></a>
    <span class="wybor__opis">Siatkówka w Kobyłce dla dzieci</span>
    <span class="wybor__przyciski">
      <a class="btn btn--zolty wybor__cta" href="{p}akademia.html#zapisy" data-cel-akcji="glowna-zapis">Zapisz córkę na darmowy trening próbny →</a>
      <a class="wybor__drugi" href="{p}partner-akademii.html" data-cel-akcji="glowna-partner-akademii">Dołącz do nas jako partner Akademii →</a>
    </span>
  </div>
  <div class="wybor__seo"><h2 class="wybor__seo-h">Klub siatkarski w Kobyłce</h2>
    <p>Volley Kobyłka ({e(C.KLUB['nazwa_prawna'])}) to drużyna kobiet Easy Wrap Volley Kobyłka grająca w 2. lidze
    oraz Akademia Siatkówki Volley – szkółka siatkarska z treningami siatkówki dla dzieci (dziewczęta z klas 3–6).
    Mecze i treningi odbywają się w hali przy PSP nr 3 w Kobyłce, ul. Załuskiego 57. Na treningi zapraszamy też dzieci
    z <a href="{p}siatkowka-dla-dzieci-wolomin.html">Wołomina</a>, <a href="{p}siatkowka-dla-dzieci-marki.html">Marek</a>,
    <a href="{p}siatkowka-dla-dzieci-zielonka.html">Zielonki</a> i <a href="{p}siatkowka-dla-dzieci-radzymin.html">Radzymina</a>.</p></div>
  <p class="wybor__dol"><span>© {rok} {e(C.KLUB['nazwa_prawna'])}</span>{licznik_html()}<a href="{p}terminarz.html">Terminarz</a><a href="{p}kontakt.html">Kontakt</a><a href="{p}polityka-prywatnosci.html">Polityka prywatności</a></p>
</main>
</body>
</html>
"""


# =====================================================================
# MODERNIZACJA 2026-12 (zaakceptowana 10.12.2026; cofnięcie: git revert commita „Modernizacja strony”)
#   • jeden nagłówek klubu z prostym menu (strona główna i część drużyny)
#   • nowa strona główna: plansze 2. liga | Akademia + sekcje pod spodem
# =====================================================================
MENU_GLOWNE = [
    (START_DRUZYNY, "Drużyna"),
    ("terminarz.html", "Terminarz i wyniki"),
    ("druzyny.html", "Kadra"),
    ("aktualnosci.html", "Aktualności"),
    ("biznes.html#partnerzy", "Partnerzy"),
    ("kontakt.html", "Kontakt"),
]
# Druga linia menu na telefonie i w stopce
MENU_DODATKOWE = [("o-klubie.html", "O klubie"), ("biznes.html", "Dla firm"),
                  ("statystyki.html", "Statystyki")]


def naglowek_klubu(p, aktywna=None, wybor=False):
    """Nagłówek klubu: herb + „Volley Kobyłka” (→ strona główna), 6 pozycji menu, przycisk zapisu do Akademii.
    Na telefonie: herb, przycisk menu; menu otwiera się na cały ekran (A+, aplikacja i social w środku)."""
    pozycje = ""
    for plik, nazwa in MENU_GLOWNE:
        biezaca = ' aria-current="page"' if aktywna and plik.split("#")[0] == aktywna else ""
        pozycje += f'<li><a href="{p}{plik}"{biezaca}>{e(nazwa)}</a></li>'
    dodatkowe = "".join(f'<li><a href="{p}{plik}">{e(n)}</a></li>' for plik, n in MENU_DODATKOWE)
    herb_k = (f'<img src="{p}img/{e(C.KLUB["herb"])}" alt="" width="40" height="48">' if jest_plik(C.KLUB["herb"])
              else herb_nasz_svg("nk__herb"))
    if wybor:
        return f"""
<header class="nk nk--wybor">
  <div class="kontener nk__wnetrze">
    <a class="nk__logo" href="{p or './'}" aria-label="Volley Kobyłka – strona główna">{herb_k}<span class="nk__nazwa">Volley<small>Kobyłka</small></span></a>
    <button class="czcionka-przycisk nk__a" type="button" aria-label="A+ – powiększ tekst na stronie" title="Powiększ tekst"><span class="czcionka-przycisk__a" aria-hidden="true">A</span><span class="czcionka-przycisk__plus" aria-hidden="true">+</span></button>
  </div>
</header>"""
    return f"""
<header class="nk">
  <div class="kontener nk__wnetrze">
    <a class="nk__logo" href="{p or './'}" aria-label="Volley Kobyłka – strona główna">{herb_k}<span class="nk__nazwa">Volley<small>Kobyłka</small></span></a>
    <nav class="nk__menu" id="menu" aria-label="Menu główne">
      <ul class="nk__lista">{pozycje}</ul>
      <div class="nk__panel">
        <ul class="nk__dodatkowe">{dodatkowe}</ul>
        <div class="nk__narzedzia">
          <button class="czcionka-przycisk" type="button" aria-label="A+ – powiększ tekst na stronie" title="Powiększ tekst"><span class="czcionka-przycisk__a" aria-hidden="true">A</span><span class="czcionka-przycisk__plus" aria-hidden="true">+</span></button>
          <button class="nk__app" type="button" data-instaluj data-aplikacja hidden>Aplikacja na telefon</button>
          <span class="nk__social">{social_linki("belka")}</span>
        </div>
      </div>
    </nav>
    <button class="czcionka-przycisk nk__a" type="button" aria-label="A+ – powiększ tekst na stronie" title="Powiększ tekst"><span class="czcionka-przycisk__a" aria-hidden="true">A</span><span class="czcionka-przycisk__plus" aria-hidden="true">+</span></button>
    <button class="menu-przycisk nk__przycisk" aria-expanded="false" aria-controls="menu"><span></span><span></span><span></span><span class="ukryte">Menu</span></button>
  </div>
</header>"""


def stopka_klubu(p, dodatki=""):
    """Wspólna stopka: klub, kontakt (bez wymyślonych numerów – tylko dane z content.py), hala, social, skróty."""
    A = C.AKADEMIA
    k = A.get("koordynator") or {}
    rok = date.today().year
    tel_ak = (f'<li>Akademia: <a href="tel:{e(k["telefon"].replace(" ", ""))}">{e(k["telefon"])}</a></li>'
              if k.get("telefon") else "")
    tel_klub = f'<li>Tel. <a href="tel:{e(C.KLUB["telefon"].replace(" ", ""))}">{e(C.KLUB["telefon"])}</a></li>' if C.KLUB.get("telefon") else ""
    skroty = "".join(f'<li><a href="{p}{plik}">{e(n)}</a></li>' for plik, n in MENU_GLOWNE + MENU_DODATKOWE)
    return f"""
<footer class="sk">
  <div class="kontener">
    <div class="sk__kolumny">
      <div class="sk__klub">
        <p class="sk__nazwa">Volley Kobyłka</p>
        <p>{e(C.KLUB['nazwa_prawna'])}<br>{e(C.KLUB['adres'])}</p>
        <ul class="sk__social">{social_linki("stopka", True)}</ul>
      </div>
      <div><h2>Kontakt</h2><ul>
        <li><a href="mailto:{e(C.KLUB['email'])}">{e(C.KLUB['email'])}</a></li>{tel_klub}
        <li><a href="{p}kontakt.html">Wszystkie dane kontaktowe →</a></li></ul></div>
      <div><h2>Hala</h2><ul>
        <li>{e(C.HALA_DOMOWA['nazwa'])}</li><li>{e(C.HALA_DOMOWA['adres'])}</li>
        <li><a href="{e(C.HALA_DOMOWA['mapa'])}" target="_blank" rel="noopener">Pokaż na mapie ↗</a></li></ul></div>
      <div><h2>Na skróty</h2><ul class="sk__skroty">{skroty}</ul></div>
    </div>
    {dodatki}
    <div class="sk__seo"><h2>Klub siatkarski w Kobyłce</h2>
      <p>Volley Kobyłka ({e(C.KLUB['nazwa_prawna'])}) to drużyna kobiet Easy Wrap Volley Kobyłka grająca w 2. lidze kobiet.
      Mecze domowe odbywają się w hali przy PSP nr 3 w Kobyłce, ul. Załuskiego 57 – wstęp wolny.</p></div>
    <div class="sk__dol"><span>© {rok} {e(C.KLUB['nazwa_prawna'])}</span>{licznik_html()}
      <a href="{p}akademia.html#ochrona">Ochrona małoletnich</a><a href="{p}polityka-prywatnosci.html">Polityka prywatności i cookies</a></div>
  </div>
</footer>"""


_DNI_MN = {"poniedziałek": "poniedziałki", "wtorek": "wtorki", "środa": "środy", "czwartek": "czwartki",
           "piątek": "piątki", "sobota": "soboty", "niedziela": "niedziele"}


def dni_mn(harmonogram):
    """[{dzien: "wtorek"}, {dzien: "czwartek"}] → „wtorki i czwartki” (kolejność z harmonogramu, bez powtórzeń)."""
    dni = []
    for x in harmonogram:
        d = _DNI_MN.get(x["dzien"].lower(), x["dzien"])
        if d not in dni:
            dni.append(d)
    return " i ".join(dni)


def gl2_mecz(p, m, mecz_partnera=None):
    """Sekcja „Najbliższy mecz”: herby, data, hala, odliczanie i przyciski. Gospodarz pierwszy."""
    if not m:
        return ""
    gosp, gosc = m["strony"]
    d = m["data"]
    kiedy = f'{DNI[d.weekday()]}, {data_pl(d, False)}'
    miejsce = skrot_hali(m.get("hala")) or ("" if not m["u_siebie"] else C.HALA_DOMOWA["nazwa"])
    adres = m.get("adres") or ("" if not m["u_siebie"] else C.HALA_DOMOWA["adres"])
    mapa = ("https://www.google.com/maps/search/?api=1&query=" + "+".join(adres.split())) if adres else None
    druz = lambda t: (f'<div class="gm__druzyna">{herb(p, t, "gm__herb")}<strong>{e(t.get("krotko") or t["nazwa"])}</strong></div>') if t else ""
    start = iso_pl(d, m.get("godzina"))
    licznik = (f'<div class="gm__licznik" data-odliczanie="{start}" aria-label="Do meczu zostało">'
               '<span><b data-j="d">0</b>dni</span><span><b data-j="h">00</b>godz.</span>'
               '<span><b data-j="m">00</b>min</span></div>') if m.get("godzina") else ""
    przyciski = ""
    if mapa:
        przyciski += f'<a class="btn btn--obrys gm__btn" href="{e(mapa)}" target="_blank" rel="noopener">Dojazd ↗</a>'
    przyciski += f'<a class="btn btn--obrys gm__btn" href="{p}terminarz.html#w-telefonie">Dodaj do kalendarza</a>'
    if C.KLUB.get("wyniki_na_zywo"):
        przyciski += f'<a class="btn btn--zolty gm__btn" href="{e(C.KLUB["wyniki_na_zywo"])}" target="_blank" rel="noopener">Wynik na żywo ↗</a>'
    dom = ""
    if mecz_partnera and mecz_partnera is not m:
        mp = mecz_partnera
        dom = (f'<p class="gm__dom">Najbliższy mecz w Kobyłce: <strong>{e(DNI[mp["data"].weekday()].lower())}, '
               f'{e(data_pl(mp["data"], False))}{" · " + e(mp["godzina"]) if mp.get("godzina") else ""}</strong> – '
               f'{e(mp["strony"][1].get("krotko") or mp["strony"][1]["nazwa"])}'
               f'{" · wstęp wolny" if C.KLUB.get("wstep_wolny") else ""}. '
               f'<a href="{p}biznes.html#partner-meczu">Zostań partnerem tego meczu →</a></p>')
    elif m["u_siebie"] and C.KLUB.get("wstep_wolny"):
        dom = '<p class="gm__dom">Gramy u siebie – <strong>wstęp wolny</strong>. Zapraszamy do hali!</p>'
    return f"""
<section class="gm" id="najblizszy-mecz" aria-labelledby="gm-tytul">
  <div class="kontener">
    <div class="gm__karta{' gm__karta--wyjazd' if not m['u_siebie'] else ''}">
      <div class="gm__gora"><h2 class="gm__tytul" id="gm-tytul">Najbliższy mecz</h2>
        <span class="gm__znacznik">{'U siebie' if m['u_siebie'] else 'Wyjazd'}</span>
        <span class="gm__liga">{e(C.DRUZYNY['seniorki']['liga'])}</span></div>
      <div class="gm__srodek">
        {druz(gosp)}
        <div class="gm__kiedy"><span class="gm__dzien">{e(kiedy)}</span><span class="gm__godz">{e(m.get('godzina') or 'godz. wkrótce')}</span>{licznik}</div>
        {druz(gosc)}
      </div>
      {f'<p class="gm__miejsce">{e(miejsce)}{" · " + e(adres) if adres and not m["u_siebie"] else ""}</p>' if miejsce or adres else ''}
      <div class="gm__przyciski">{przyciski}</div>
    </div>
    {dom}
  </div>
</section>"""


def gl2_druzyna(p, wiersz, tabela, ostatni, kadra, opis_druzyny):
    """Sekcja drużyny na stronie głównej: liczby sezonu, początek tabeli, ostatni wynik i zdjęcia zawodniczek."""
    liczby = ""
    if wiersz:
        w = wiersz
        liczby = "".join(f'<li><strong>{e(v)}</strong><span>{e(t)}</span></li>' for v, t in [
            (f'{w["lp"]}.', "miejsce"), (w["pkt"], "punktów"), (f'{w["zwyciestwa"]}/{w["mecze"]}', "wygranych"),
            (f'{w["sety_plus"]}:{w["sety_minus"]}', "sety")])
        liczby = f'<ul class="gd__liczby">{liczby}</ul>'
    wiersze = ""
    pokaz = tabela[:5]
    if wiersz and wiersz not in pokaz:
        pokaz = tabela[:4] + [wiersz]
    for t in pokaz:
        d = opis_druzyny(t["nazwa"])
        wiersze += (f'<tr{" class=nasz" if t["nasz"] else ""}><td>{t["lp"]}</td><td><span class="tabela__druzyna">'
                    f'{herb(p, d, "tabela__herb")}{e(d["krotko"])}</span></td><td>{t["mecze"]}</td><td class="pkt">{t["pkt"]}</td></tr>')
    tab = (f'<table class="gd__tabela"><caption class="ukryte">Początek tabeli</caption><thead><tr><th scope="col">#</th>'
           f'<th scope="col">Drużyna</th><th scope="col" title="Mecze">M</th><th scope="col">Pkt</th></tr></thead>'
           f'<tbody>{wiersze}</tbody></table>') if wiersze else ""
    ost = ""
    if ostatni:
        g, h = ostatni["strony"]
        ost = (f'<div class="gd__ostatni"><span class="gd__ost-et{"" if ostatni["wygrana"] else " gd__ost-et--p"}">'
               f'Ostatni mecz · {"wygrana" if ostatni["wygrana"] else "porażka"}</span>'
               f'<strong class="gd__ost-wynik">{e(ostatni["wynik"])}</strong>'
               f'<span class="gd__ost-pary">{e(g["krotko"])} – {e(h["krotko"])}</span>{sety_html(ostatni)}</div>')
    zdjecia = "".join(
        f'<li><a href="{p}{adres_profilu(z)}">{img(p, z["zdjecie"], "", "gd__foto", sizes="(max-width: 899px) 46vw, 200px")}'
        f'<span class="gd__nr">{z["numer"]}</span><span class="gd__imie">{e(z["imie"])} <b>{e(z["nazwisko"])}</b></span>'
        f'<span class="gd__poz">{e(z.get("pozycja") or "")}</span></a></li>'
        for z in kadra[:6] if jest_plik(z.get("zdjecie")))
    return f"""
<section class="gd" id="druzyna" aria-labelledby="gd-tytul">
  <div class="kontener">
    <div class="gd__naglowek"><p class="gd__nad">2. liga kobiet · sezon 2026/27</p>
      <h2 class="gd__tytul" id="gd-tytul">Easy Wrap Volley <span>Kobyłka</span></h2>
      <a class="gd__link" href="{p}{START_DRUZYNY}">Strona drużyny →</a></div>
    <div class="gd__siatka">
      <div class="gd__panel">{liczby}{tab}<a class="gd__link-tab" href="{p}terminarz.html#tabela">Pełna tabela i terminarz →</a></div>
      {ost}
    </div>
    {f'<ul class="gd__kadra">{zdjecia}</ul>' if zdjecia else ''}
    <p class="gd__cta"><a class="btn btn--granat" href="{p}druzyny.html">Poznaj całą kadrę →</a></p>
  </div>
</section>"""


def gl2_akademia(p):
    """Sekcja Akademii na stronie głównej – fakty z content.AKADEMIA, trenerka, zapis i telefon."""
    A = C.AKADEMIA
    h = A.get("harmonogram") or []
    dni = dni_mn(h)
    godz = f'{h[0]["od"]}–{h[0]["do"]}' if h else ""
    tr = (A.get("trenerzy") or [{}])[0]
    k = A.get("koordynator") or {}
    ceny = A.get("cennik") or []
    od = min((c["cena"] for c in ceny), key=lambda s: int("".join(ch for ch in s if ch.isdigit()) or 0)) if ceny else None
    fakty = [("Dla kogo", "dziewczęta z klas 3–6"), ("Kiedy", f"{dni}, {godz}" if dni else ""),
             ("Gdzie", "hala przy PSP nr 3 w Kobyłce"), ("Start", "pierwszy trening gratis")]
    if od:
        fakty.append(("Cena", f"od {od}"))
    fakty_html = "".join(f'<li><span>{e(a)}</span><strong>{e(b)}</strong></li>' for a, b in fakty if b)
    trenerka = ""
    if tr.get("imie"):
        foto = img(p, tr.get("zdjecie"), "", "ga__trenerka-foto") if jest_plik(tr.get("zdjecie")) else ""
        trenerka = (f'<figure class="ga__trenerka">{foto}<figcaption><strong>{e(tr["imie"])} {e(tr["nazwisko"])}</strong>'
                    f'<span>prowadzi zajęcia · rozgrywająca Easy Wrap Volley w 2. lidze</span></figcaption></figure>')
    logo = (f'<img class="ga__logo" src="{p}img/{e(A["logo"])}" alt="" width="120" height="120" loading="lazy">'
            if jest_plik(A.get("logo")) else "")
    tel = (f'<a class="btn btn--obrys btn--jasny" href="tel:{e(k["telefon"].replace(" ", ""))}">Zadzwoń: {e(k["telefon"])}</a>'
           if k.get("telefon") else "")
    return f"""
<section class="ga" id="akademia" aria-labelledby="ga-tytul">
  <div class="kontener ga__siatka">
    <div class="ga__tekst">
      <div class="ga__nad">{logo}<p>Akademia Siatkówki Volley</p></div>
      <h2 class="ga__tytul" id="ga-tytul">Siatkówka dla dziewcząt <span>w Kobyłce</span></h2>
      <p class="ga__opis">Pierwsze odbicia, gry i drużyna. Zajęcia prowadzi zawodniczka, która sama gra w 2. lidze.
      Zacznij od jednego, bezpłatnego treningu próbnego.</p>
      <ul class="ga__fakty">{fakty_html}</ul>
      <div class="ga__przyciski"><a class="btn btn--zolty" href="{p}akademia.html#zapisy" data-cel-akcji="glowna-ak-zapis">Zapisz córkę na darmowy trening próbny →</a>{tel}</div>
      <a class="ga__link" href="{p}akademia.html">Wszystko o Akademii: cennik, plan, FAQ →</a>
    </div>
    {trenerka}
  </div>
</section>"""


def karta_newsa_v(p, n, folder="aktualnosci"):
    """Karta aktualności w pionie: zdjęcie u góry (całe, bez ucinania napisów z grafik), kategoria, data, tytuł."""
    d = date.fromisoformat(n["data"])
    foto = (img(p, n.get("zdjecie"), "", "nv__img", sizes="(max-width: 639px) 112px, (max-width: 899px) 50vw, (max-width: 1199px) 33vw, 390px")
            if jest_plik(n.get("zdjecie")) else "")
    if not foto:
        foto = f'<img class="nv__herb" src="{p}img/herby/easy-wrap-volley.webp" alt="" loading="lazy">'
    return (f'<a class="nv" href="{p}{folder}/{e(n["adres"])}.html" data-kategoria="{e(n["kategoria"].lower())}">'
            f'<span class="nv__foto">{foto}</span><span class="nv__tekst"><span class="nv__meta"><span class="nv__kat">{e(n["kategoria"])}</span>'
            f'<time datetime="{d.isoformat()}">{e(data_pl(d))}</time></span><h3 class="nv__tytul">{e(n["tytul"])}</h3></span></a>')


def gl2_newsy(p, newsy):
    if not newsy:
        return ""
    return f"""
<section class="gn" aria-labelledby="gn-tytul">
  <div class="kontener">
    <div class="gn__naglowek"><h2 class="gn__tytul" id="gn-tytul">Aktualności</h2><a class="gd__link" href="{p}aktualnosci.html">Wszystkie aktualności →</a></div>
    <div class="gn__siatka">{''.join(karta_newsa_v(p, n) for n in newsy)}</div>
  </div>
</section>"""


def opis_partnera(s):
    """Krótki podpis pod logo partnera (rola i adres), np. partner treningowy w Kobyłce."""
    czesci = "".join(f"<span>{e(x)}</span>" for x in (s.get("opis"), s.get("adres")) if x)
    return f'<span class="logo-opis">{czesci}</span>'


def gl2_partnerzy(p):
    """Pas partnerów: Partner Główny większy, reszta w równych kafelkach (bez powtórzeń)."""
    tyt = [s for s in C.SPONSORZY.values() if s["poziom"] == "tytularny"]
    reszta = [s for s in C.SPONSORZY.values() if s["poziom"] != "tytularny"]
    def logo(s, kl):
        wn = img(p, s.get("logo"), s["nazwa"], "gp__img", sizes="320px" if "duze" in kl else "110px") or f"<span>{e(s['nazwa'])}</span>"
        if s.get("opis") or s.get("adres"):
            wn += opis_partnera(s)
        if s.get("www"):
            return f'<a class="{kl}" href="{e(s["www"])}" target="_blank" rel="noopener" title="{e(s["nazwa"])}">{wn}</a>'
        return f'<span class="{kl}" title="{e(s["nazwa"])}">{wn}</span>'
    return f"""
<section class="gp" id="partnerzy" aria-labelledby="gp-tytul">
  <div class="kontener">
    <div class="gn__naglowek"><h2 class="gn__tytul" id="gp-tytul">Partnerzy klubu</h2><a class="gd__link" href="{p}biznes.html">Dołącz do partnerów →</a></div>
    <div class="gp__uklad">
      <div class="gp__glowny"><span class="gp__et">Partner Główny</span>{''.join(logo(s, 'gp__logo gp__logo--duze') for s in tyt)}</div>
      <div class="gp__siatka">{''.join(logo(s, 'gp__logo') for s in reszta)}</div>
    </div>
  </div>
</section>"""


def strona_glowna_v2(p, wersja, m=None, mecz_partnera=None, lider=False, wiersz=None, tabela=(), ostatni=None,
                     kadra=(), newsy=(), opis_druzyny=None):
    """volleykobylka.pl – strona główna = tylko wybór: Easy Wrap Volley (2. liga) albo Akademia (decyzja klubu, 21.12.2026)."""
    A = C.AKADEMIA
    logo_ak = (f'<img class="w2__logo-ak" src="{p}img/{e(A["logo"])}" alt="" width="200" height="200">'
               if jest_plik(A.get("logo")) else "")
    mp = opis_meczu_partnera(mecz_partnera)
    kogo = "do lidera" if lider else "do nas"
    tekst_partnera = (f'<span class="wb__tekst">Zostań partnerem meczu</span>'
                      + (f'<span class="wb__pod">z {e(mp["krotko"])} · {e(mp["data"])}</span>' if mp else ""))
    # Zdjęcie zawodniczki na planszy drużyny: codziennie inna zawodniczka z kadry (bez JS, bez podwójnego pobierania).
    #   Prawdziwe zdjęcia z sesji – tylko wycięte tło, bez zmian twarzy.
    z_foto = [z for z in kadra if jest_plik(z.get("zdjecie"))]
    postacie = ""
    if z_foto:
        z = z_foto[date.today().toordinal() % len(z_foto)]
        foto = src_img(p, z["zdjecie"])
        szer = _szerokosc(z["zdjecie"])
        if szer and z["zdjecie"].lower().endswith(".webp"):
            WARIANTY.add((z["zdjecie"], szer))
            foto = foto.replace("img/", f"img/_w{szer}/", 1)
        postacie = (f'<img class="w2__postac" src="{foto}" alt="" width="368" height="450" fetchpriority="high">'
                    f'<span class="w2__podpis">#{z["numer"]} {e(z["imie"])} {e(z["nazwisko"])}</span>')
    znaczek = (f'Lider 2. ligi kobiet · grupa 2' if lider else C.DRUZYNY['seniorki']['liga'])
    h = A.get("harmonogram") or []
    witryna = json.dumps({"@context": "https://schema.org", "@type": "WebSite", "name": "Volley Kobyłka",
                          "alternateName": ["KS Volley Kobyłka", C.KLUB["nazwa_prawna"], "Easy Wrap Volley Kobyłka"],
                          "url": C.KLUB["adres_strony"].rstrip("/") + "/", "inLanguage": "pl-PL"}, ensure_ascii=False)
    return f"""{glowa("Volley Kobyłka – klub siatkarski: 2. liga kobiet i Akademia",
                 "Volley Kobyłka – klub siatkarski w Kobyłce: Easy Wrap Volley w 2. lidze kobiet i Akademia Siatkówki "
                 "dla dziewcząt z klas 3–6. Pierwszy trening gratis. Hala przy PSP nr 3 w Kobyłce.", p, wersja)}
<body class="strefa-glowna">
<script type="application/ld+json">{witryna}</script>
<a class="przeskocz" href="#tresc">Przejdź do treści</a>
{naglowek_klubu(p, "", wybor=True)}
<main id="tresc">
  <h1 class="ukryte">Volley Kobyłka – klub siatkarski w Kobyłce: Easy Wrap Volley w 2. lidze kobiet i Akademia Siatkówki Volley</h1>
  <section class="w2" aria-label="Wybierz: drużyna albo Akademia">
    <div class="w2__pole w2__pole--druzyna">
      <div class="w2__tresc">
        <span class="w2__znaczek">{e(znaczek)}</span>
        <a class="w2__nazwa" href="{p}{START_DRUZYNY}">Easy Wrap Volley<small>Kobyłka</small></a>
        <p class="w2__opis">Siatkarki z Kobyłki. Mecze w hali przy PSP nr 3{' – wstęp wolny' if C.KLUB.get('wstep_wolny') else ''}.</p>
        <span class="wb">
          <a class="wb__btn wb__btn--glowny" href="{p}{START_DRUZYNY}" data-cel-akcji="glowna-druzyna"><span class="wb__tekst">Mecze i drużyna</span><span class="wb__strzalka" aria-hidden="true">→</span></a>
          <a class="wb__btn wb__btn--drugi" href="{p}biznes.html#partner-meczu" data-cel-akcji="glowna-partner-meczu"><span class="wb__kol">{tekst_partnera}</span><span class="wb__strzalka" aria-hidden="true">→</span></a>
        </span>
      </div>
      <div class="w2__postacie" aria-hidden="true">{postacie}</div>
    </div>
    <div class="w2__pole w2__pole--akademia">
      <div class="w2__tresc">
        <span class="w2__ak-gora">{logo_ak}<span class="w2__znaczek w2__znaczek--ak">Pierwszy trening gratis</span></span>
        <a class="w2__nazwa" href="{p}akademia.html">Akademia Siatkówki<small>Volley</small></a>
        <p class="w2__opis">Siatkówka dla dziewcząt z klas 3–6{(', ' + dni_mn(h) + ' ' + h[0]["od"]) if h else ''}.</p>
        <span class="wb">
          <a class="wb__btn wb__btn--glowny" href="{p}akademia.html#zapisy" data-cel-akcji="glowna-zapis"><span class="wb__tekst">Darmowy trening próbny</span><span class="wb__strzalka" aria-hidden="true">→</span></a>
          <a class="wb__btn wb__btn--drugi" href="{p}partner-akademii.html" data-cel-akcji="glowna-partner-akademii"><span class="wb__kol"><span class="wb__tekst">Partner Akademii</span><span class="wb__pod">dla firm z okolicy</span></span><span class="wb__strzalka" aria-hidden="true">→</span></a>
        </span>
      </div>
    </div>
  </section>
</main>
<footer class="stopka-mini"><div class="kontener">© {date.today().year} {e(C.KLUB["nazwa_prawna"])} · <a href="{p}kontakt.html">Kontakt</a> · <a href="{p}polityka-prywatnosci.html">Polityka prywatności</a> · <a href="{p}akademia.html#ochrona">Ochrona małoletnich</a></div></footer>
</body>
</html>
"""
