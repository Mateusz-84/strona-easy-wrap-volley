# =====================================================================
#  CONTENT.PY – WSZYSTKIE TREŚCI STRONY EASY WRAP VOLLEY KOBYŁKA
# ---------------------------------------------------------------------
#  To jedyny plik, który edytujesz na co dzień.
#  Po zmianie uruchom:  python build.py   → gotowa strona w folderze "strona/"
#  (Na GitHubie strona buduje się i wgrywa sama – patrz INSTRUKCJA.md)
#
#  ZASADY:
#   • Tekst zawsze w cudzysłowie: "Anna"
#   • Każdy element listy kończy się przecinkiem: { ... },
#   • Daty:  "2026-10-24"  (rok-miesiąc-dzień),  godziny: "18:00"
#   • Pusta wartość = None  (bez cudzysłowu), np. brak zdjęcia: "zdjecie": None
#   • Zdjęcia wrzucaj do folderu img/ (najlepiej WebP), tu wpisz ścieżkę
#     względem img/, np. "zawodniczki/anna-nowak.webp"
#   • Brakujące zdjęcie NIE psuje strony – pojawi się grafika zastępcza.
#
#  Dane oznaczone „PRZYKŁAD” trzeba podmienić na prawdziwe.
# =====================================================================


# ---------------------------------------------------------------------
# 1. DANE KLUBU
# ---------------------------------------------------------------------
KLUB = {
    "nazwa": "Easy Wrap Volley Kobyłka",
    "nazwa_krotka": "Easy Wrap Volley",
    "volleybox": "https://women.volleybox.net/pl/klub-sportowy-volley-kobylka-t18343",  # profil drużyny na Volleybox
    "nazwa_prawna": "Klub Sportowy Volley",
    "adres": "ul. ks. Marcina Załuskiego 57, 05-230 Kobyłka",
    "email": "kontakt@volleykobylka.pl",
    "telefon": None,                         # brak – wpisz, gdy będzie
    # Dane rejestrowe – pokazują się w polityce prywatności (administrator danych)
    "krs": "0000921839", "nip": "1251723179", "regon": "389970100",
    "herb": "herby/easy-wrap-volley.svg",    # oficjalny herb z księgi znaku – gdy wrzucisz ten plik, ma pierwszeństwo
    # Dopóki nie ma pliku powyżej, herb pobiera się z VolleyStation (raz, potem leży w img/herby/)
    "herb_volleystation": "https://assets.volleystation.com/website/teams/2248406/badge.png",
    "facebook": "https://www.facebook.com/101162122310332",   # strona Easy Wrap Volley (adres po ID strony)
    "instagram": "https://instagram.com/easy_wrap_volley_kobylka",
    "youtube": "https://youtube.com/@ks_Volley",
    # Drobny dopisek na dole automatycznych grafik „Wynik meczu” (None = bez dopisku)
    # Mecze u siebie: dopisek „Wstęp wolny” na plakacie meczu i w kartach (False = bez dopisku)
    "wstep_wolny": True,
    "dopisek_grafiki": "Zadanie współfinansowane ze środków Miasta Kobyłka",
    # Wynik na żywo w trakcie meczu – przycisk na planszy meczu (od pierwszego gwizdka przez ok. 2,5 h)
    "wyniki_na_zywo": "https://2ligakobiet.volleystation.com/pl/",
    "adres_strony": "https://volleykobylka.pl/",
    # Tytuł strony głównej drużyny w Google (karta przeglądarki i wyniki wyszukiwania)
    "tytul_glowny": "Easy Wrap Volley Kobyłka – siatkówka kobiet | Volley Kobyłka",
    "opis": "Siatkówka kobiet Kobyłka – Easy Wrap Volley (Volley Kobyłka), 2. liga kobiet. Terminarz, wyniki, "
            "tabela, kadra i aktualności. Mecze w hali przy PSP nr 3 w Kobyłce, ul. Załuskiego 57.",
}

# Hala, w której gramy u siebie (używana przy meczach wpisanych ręcznie)
HALA_DOMOWA = {
    "nazwa": "Hala przy PSP nr 3 w Kobyłce",
    "adres": "ul. ks. Marcina Załuskiego 57, Kobyłka",
    "mapa": "https://www.google.com/maps?cid=16948559004742983537",   # profil „Klub Sportowy Volley” w Mapach Google
}

# Zdjęcia w nagłówkach stron (ścieżki względem img/).
#   Wystarczy wrzucić plik o podanej nazwie do img/naglowki/ – pojawi się sam.
#   Brak pliku = nagłówek bez zdjęcia (sam tytuł na granatowym tle).
#   Najlepiej poziome zdjęcia ok. 1600×1000 px w formacie WebP.
ZDJECIA_NAGLOWKOW = {
    "plakat_meczu": "naglowki/plakat-meczu.webp",   # plakat na stronie głównej (gdy mecz nie ma własnego "zdjecie_plakatu")
    "terminarz":    "naglowki/terminarz.webp",
    "druzyny":      "naglowki/druzyny.webp",
    "aktualnosci":  "naglowki/aktualnosci.webp",
    "galeria":      "naglowki/galeria.webp",
    "sponsorzy":    "naglowki/sponsorzy.webp",
    "o-klubie":     "naglowki/o-klubie.webp",
    "sklep":        "naglowki/sklep.webp",
    "kontakt":      "naglowki/kontakt.webp",
    "polityka":     None,
    "404":          None,
}

# ---------------------------------------------------------------------
# POSTY Z INSTAGRAMA / FACEBOOKA (oficjalne API Meta)
#   Strona sama bierze zdjęcia z postów klubu – rozpoznaje je po hashtagach.
#   Wymaga tokenu Meta (sekret META_TOKEN na GitHubie) – patrz INSTRUKCJA.md.
#   Bez tokenu wszystko działa dalej – zdjęcia można wrzucać ręcznie.
# ---------------------------------------------------------------------
META = {
    "zrodlo": "instagram",              # "instagram" albo "facebook"
    "instagram_id": None,               # ID konta firmowego IG (w cudzysłowie), np. "17841400000000000"
    "facebook_id": None,                # ID strony FB, np. "100000000000000"
}

# AKTUALNOŚCI Z FACEBOOKA – same się dodają, osobno dla drużyny i dla Akademii.
#   Strona sprawdza nowe posty 9 razy na dobę (o godzinach z listy "godziny", czas polski).
#   Z opisu posta znika część z oznaczeniami sponsorów (wszystko pod kreską „_________”),
#   dopiski typu @obserwujący i hashtagi na końcu. Zdjęcie posta zapisuje się na naszym serwerze.
#   Wymaga tokenów stron FB w sekrecie GitHuba META_TOKEN (oba tokeny, kolejność dowolna) – patrz INSTRUKCJA.md.
#   Bez tokenu strona pokazuje ostatnio zapisane posty (dane/aktualnosci_fb_*.json).
POSTY_FB = {
    "wlaczone": True,
    "godziny": [2, 4, 7, 9, 12, 14, 16, 18, 22],  # o której sprawdzać nowe posty (czas polski)
    "ile": 12,                          # ile ostatnich postów pokazywać (gdy brak "pobierz")
    "pobierz": 50,                      # ile ostatnich postów pobierać przy każdym sprawdzeniu
    "archiwum": True,                   # starsze posty zostają na stronie – ich adresy nie znikają z Google
    "usun_hashtagi": True,              # hashtagi na końcu opisu nie trafiają na stronę
    # Posty z FB, których NIE pokazywać na stronie (numer posta = koniec linku do posta na FB)
    "ukryj": [
        "101162122310332_1153563727060994",   # „FORTIS GO MVP MECZU!” – dubel posta „FortisGO Zdrowa Energia MVP meczu!” (22.11.2026)
    ],
    # "strona" = fragment nazwy strony na Facebooku – po nim strona rozpoznaje, który token jest czyj
    # "id" = numer strony na Facebooku (potrzebny, gdy dostęp do strony jest przez konto firmowe Meta)
    "druzyna":  {"kategoria": "Seniorki", "strona": "Easy Wrap Volley", "id": "101162122310332"},
    "akademia": {"kategoria": "Akademia", "strona": "Akademia Siatkówki Volley", "id": "108955808681291"},
}

# Zapowiedź meczu – plakat pokazywany przez kilka sekund po wejściu na stronę główną.
#   Strona szuka posta z plakatem NAJBLIŻSZEGO meczu. Post jest uznany za zapowiedź, gdy:
#    • ma zdjęcie i ukazał się w ciągu "dni_przed" dni przed meczem,
#    • w opisie jest nazwa lub miasto rywala (np. „ŁKS”, „Łódź”), data meczu (np. „17.10”)
#      albo jedno ze "slowa_zapowiedzi".
#   Hashtagi klubu (np. #100LatSportuWkobylce) tylko pomagają wybrać, gdy pasuje kilka postów.
#   Jeśli plakat się nie pojawia – dopisz w opisie posta np. „Zapowiedź” albo nazwę rywala.
ZAPOWIEDZ = {
    "wlaczona": True,
    "dni_przed": 7,
    "slowa_zapowiedzi": ["zapowiedź", "zapowiedz", "#zapowiedz"],
    "hashtagi_klubu": ["#100LatSportuWkobylce", "#EasyWrapVolley"],
    "plik_reczny": None,                # np. "zapowiedz/kalisz.webp" – ma pierwszeństwo przed FB/IG
    "sekundy": 3,                       # jak długo widać plakat
    "raz_na_wizyte": True,              # True = pokaż tylko przy pierwszym wejściu (nie po każdym odświeżeniu)
}

# Rolka z życzeniami – nakładka z filmem przy KAŻDYM otwarciu wybranych stron, tylko w podanych dniach
#   (daty włącznie, czas polski). Po dacie "do" znika sama. Film pionowy 9:16 (mp4 H.264) i okładka leżą w img/zyczenia/.
#   Podgląd poza terminem: dopisz do adresu ?zyczenia=1
ZYCZENIA = {
    "wlaczone": True,
    "od": "2026-12-24",
    "do": "2026-12-26",
    "film": "zyczenia/swieta-2026.mp4",
    "okladka": "zyczenia/swieta-2026.webp",
    "opis": "Życzenia świąteczne od drużyny Easy Wrap Volley Kobyłka",
    "strony": ["easy-wrap-volley.html", "biznes.html", "akademia.html"],   # 2. liga, partner meczu, Akademia
}

# Zdjęcie w tle karty WYGRANEGO meczu („znak wodny”).
#   Źródło: post opublikowany do kilku dni po meczu z hashtagiem (np. #wygrana).
#   Ręcznie: wrzuć zdjęcie do img/wyniki/ z nazwą <drużyna>-<data meczu>,
#   np. img/wyniki/seniorki-2026-10-17.webp (albo .jpg) – pojawi się samo.
ZDJECIA_WYGRANYCH = {
    "wlaczone": True,
    "hashtagi": ["#wygrana", "#zwyciestwo", "#zwycięstwo", "#wynik"],
    "dni_po_meczu": 3,                  # ile dni po meczu szukać posta
}



# ---------------------------------------------------------------------
# 2. DRUŻYNY  (klucz, np. "seniorki", używany niżej przy meczach i kadrze)
# ---------------------------------------------------------------------
DRUZYNY = {
    "seniorki": {
        "nazwa": "Easy Wrap Volley Kobyłka",
        "krotko": "Seniorki",
        "liga": "2. liga kobiet · grupa 2",
        "opis": "Pierwsza drużyna klubu. Gramy w 2. lidze kobiet (grupa 2).",
        "zdjecie": None,                     # zdjęcie drużynowe, np. "druzyny/seniorki.webp"
    },
    "akademia": {
        "nazwa": "Akademia Siatkówki Volley",
        "krotko": "Akademia",
        "liga": "Turnieje i rozgrywki młodzieżowe",
        "opis": "Grupy dziecięce i młodzieżowe.",
        "zdjecie": None,
    },
}


# ---------------------------------------------------------------------
# 3. AUTOMATYCZNE POBIERANIE ZE STRON ZWIĄZKOWYCH
#   build.py sam pobiera daty, godziny, hale, wyniki, sety i tabelę.
#   NIE trzeba ich wpisywać ręcznie.
#   Gdy strona związku nie działa, użyte zostaną ostatnio pobrane dane
#   (plik dane/kopia_zwiazkowa.json) – strona nigdy nie zostanie „wyczyszczona”.
#
#   SKĄD CO BIERZEMY:
#   • terminarz i godzina meczu  → WSMWZPS (mazowiecki związek)
#   • tabela, wyniki i sety      → PZPS (2. liga kobiet, grupa 2)
#   • mecze, których nie ma w WSMWZPS (wyjazdy poza Mazowsze) → lista meczów PZPS
# ---------------------------------------------------------------------
ZRODLA_ZWIAZKOWE = [
    {
        "druzyna": "seniorki",                          # klucz z DRUZYNY

        # Terminarz – System Obsad Sędziowskich WSMWZPS
        "terminarz": "https://obsady.wsmwzps.pl/index.php?mode=4&type=12",
        "terminarz_sekcja": "II liga kobiet",           # nagłówek sekcji na tej stronie
        "nazwa_w_terminarzu": "EASY WRAP Volley Kobyłka",

        # Tabela i wyniki – System Obsad Sędziowskich PZPS
        "tabela": "https://sedziowie.pzps.pl/system/index.php?mode=12&type=8",
        "tabela_grupa": "Grupa 2",
        "nazwa_w_tabeli": "EASY WRAP Volley Kobyłka",

        # Zapas: pełna lista meczów PZPS (też mecze poza Mazowszem, hala)
        "terminarz_zapasowy": "https://sedziowie.pzps.pl/system/mecze-II-liga-kobiet/",

        # Godzina z minutami ":33" (np. 17:33) to w systemie obsad znacznik
        # „godzina jeszcze nieustalona” – strona pokaże wtedy „godzina wkrótce”.
        "godzina_zastepcza_minuty": "33",
    },
    # Kolejna drużyna (np. 3. liga) = kolejny taki blok
]


# ---------------------------------------------------------------------
# 4. RYWALE
#   Ten sam klub bywa różnie nazwany w WSMWZPS i PZPS – w "nazwy_w_zwiazkach"
#   są wszystkie warianty. Dzięki temu strona łączy mecze z obu źródeł
#   i pokazuje krótką nazwę oraz herb.
#
#   HERBY:
#   • "herb_volleystation" – adres logo z VolleyStation. Przy budowaniu logo
#     pobiera się RAZ do img/herby/<klucz>.png (lub .jpg) i potem leży w repozytorium.
#     Adres znajdziesz na stronie 2ligakobiet.volleystation.com: prawy klik na
#     logo drużyny → „Kopiuj adres obrazu”.
#   • "herb" – własny plik w img/herby/ (ma pierwszeństwo przed VolleyStation).
#   • bez obu – tarcza z inicjałami w kolorze "kolor".
#   VOLLEYBOX: "volleybox" – profil drużyny na women.volleybox.net (nazwa drużyny w tabeli i przy meczach staje się linkiem).
#   Nowy rywal, którego tu nie ma, też się wyświetli (pełną nazwą).
# ---------------------------------------------------------------------
VS = "https://assets.volleystation.com/website/teams/"
VB_PROFIL = "https://women.volleybox.net/pl/"           # skrót do profili drużyn na Volleybox   # skrót do adresów logo

RYWALE = {
    "varsovia":    {"skrot": "AZS AWF Varsovia", "herb": None, "volleybox": VB_PROFIL + "azs-awf-warszawa-t5635",
                    "kolor": "#7A1F2B",
                    "herb_volleystation": VS + "2248407/badge.jpg",
                    "nazwy_w_zwiazkach": ["AZS AWF Varsovia", "AZS AWF Warszawa"]},
    "aleksandrow": {"skrot": "Libero Aleksandrów Ł.", "herb": None, "volleybox": VB_PROFIL + "libero-vip-gwarant-aleksandrow-lodzki-t2015",
                    "kolor": "#C8102E",
                    "herb_volleystation": VS + "2248408/badge.png",
                    "nazwy_w_zwiazkach": ["Libero VIP Gwarant Aleksandrów Łódzki",
                                          "Libero VIP Biesiadowo Aleksandrów Łódzki"]},
    "mos-wola":    {"skrot": "MOS Wola AZS", "herb": None, "volleybox": VB_PROFIL + "azs-warszawa-t16855",
                    "kolor": "#1B5E20",
                    "herb_volleystation": VS + "2248410/badge.png",
                    "nazwy_w_zwiazkach": ["MOS Wola AZS Warszawa", "AZS Warszawa"]},
    "bielsk":      {"skrot": "TPS Bielsk Podlaski", "herb": None, "volleybox": VB_PROFIL + "tps-bielsk-podlaski-t28872",
                    "kolor": "#0D47A1",
                    "herb_volleystation": VS + "2248412/badge.jpg",
                    "nazwy_w_zwiazkach": ["TPS Bielsk Podlaski", "Towarzystwo Piłki Siatkowej Bielsk Podlaski"]},
    "lks-lodz":    {"skrot": "ŁKS AZS UMED Łódź", "herb": None, "volleybox": VB_PROFIL + "lks-lodz-ii-t12781",
                    "kolor": "#B71C1C",
                    "herb_volleystation": VS + "2248414/badge.png",
                    "nazwy_w_zwiazkach": ["ŁKS AZS UMED Łódź"]},
    "kalisz":      {"skrot": "MKS Kalisz II", "herb": None, "volleybox": VB_PROFIL + "energa-mks-kalisz-ii-t14031",
                    "kolor": "#E65100",
                    "herb_volleystation": VS + "2248416/badge.png",
                    "nazwy_w_zwiazkach": ["MKS Kalisz II", "Energa MKS Kalisz II"]},
    "krotka":      {"skrot": "MUKS Krótka", "herb": None, "volleybox": VB_PROFIL + "muks-krotka-mysiadlo-t19526",
                    "kolor": "#4A148C",
                    "herb_volleystation": VS + "2248417/badge.png",
                    "nazwy_w_zwiazkach": ["MUKS Krótka", "MUKS Krótka Mysiadło"]},
    "barycz":      {"skrot": "Barycz Janków P.", "herb": None, "volleybox": VB_PROFIL + "glks-barycz-jankow-przygodzki-t20015",
                    "kolor": "#00695C",
                    "herb_volleystation": VS + "2248415/badge.jpeg",
                    "nazwy_w_zwiazkach": ["MAPEI BARYCZ Janków Przygodzki", "GLKS Barycz Janków Przygodzki"]},
    "lask":        {"skrot": "Łaskovia Łask", "herb": None, "volleybox": VB_PROFIL + "sms-ostrow-laskovia-lask-t22245",
                    "kolor": "#283593",
                    "herb_volleystation": VS + "2248413/badge.png",
                    "nazwy_w_zwiazkach": ["SMS Ostrów Łaskovia Łask", "ŁMLKS Łaskovia Łask"]},
    "legionovia":  {"skrot": "Legionovia II", "herb": None, "volleybox": VB_PROFIL + "pge-lts-legionovia-legionowo-t17345",
                    "kolor": "#AD1457",
                    "herb_volleystation": VS + "2248411/badge.png",
                    "nazwy_w_zwiazkach": ["PGE LTS Legionovia Legionowo II", "PGE LTS Legionovia Legionowo 2"]},
    "raszyn":      {"skrot": "Orlęta Raszyn", "herb": None, "volleybox": VB_PROFIL + "uks-orleta-raszyn-t28575",
                    "kolor": "#2E7D32",
                    "herb_volleystation": VS + "2248409/badge.png",
                    "nazwy_w_zwiazkach": ["GKS Orlęta Raszyn", "UKS Orlęta Raszyn"]},
}


# ---------------------------------------------------------------------
# 5. MECZE – UZUPEŁNIENIA I MECZE SPOZA ZWIĄZKU
#
#   A) UZUPEŁNIENIE meczu ligowego (pobranego automatycznie):
#      wpisz "druzyna" i "data" meczu oraz to, czego związek nie podaje:
#      sponsor meczu, zdjęcie na plakat, MVP, link do relacji, transmisja.
#      Możesz też poprawić godzinę – wpisana tu wygrywa ze związkiem.
#
#   B) MECZ SPOZA ZWIĄZKU (sparing, turniej Akademii):
#      wpisz komplet: druzyna, data, godzina, gospodarz, gosc, hala.
#      Po meczu: "wynik": "3:1" (gospodarz:gość), "sety": ["25:21", ...]
# ---------------------------------------------------------------------
MECZE = [
    # A) uzupełnienie meczu ligowego
    {
        "druzyna": "seniorki", "data": "2026-10-24",
        "sponsor_meczu": "easy-wrap",                   # klucz z SPONSORZY albo None
        "zdjecie_plakatu": "plakaty/zawodniczka.webp",  # wycięta postać; brak pliku = grafika zastępcza
        "transmisja": "https://youtube.com/@ks_Volley",
        "mvp": None,
        "relacja": None,                                # adres newsa po meczu
    },
    {
        "druzyna": "seniorki", "data": "2026-10-17",
        "mvp": None,                                    # np. "Klaudia Kucharska"
        "relacja": None,                                # relacja z FB podpina się sama (post z wynikiem)
    },

    # B) turniej Akademii – wzór (odkomentuj i uzupełnij, gdy będzie prawdziwy):
    # {
    #     "druzyna": "akademia", "data": "2026-11-08", "godzina": "10:00",
    #     "gospodarz": "Turniej Akademii", "gosc": None,
    #     "hala": "Hala Sportowa przy PSP nr 3 w Kobyłce",
    # },
]


# ---------------------------------------------------------------------
# 6. KADRA – sezon 2026/27
#   Imiona i nazwiska wg VolleyStation, numery i pozycje wg trenera (18.10.2026).
#   zdjecie: plik z img/zawodniczki/ (wycięta postać, WebP, przezroczyste tło)
#            None → stylowa karta z numerem i inicjałami w barwach klubu
#   Opcjonalnie (pokażą się po najechaniu / dotknięciu karty):
#     "urodzona": "2001-03-12", "w_klubie_od": 2021, "wzrost": 181 (cm), "zasieg": 300 (cm, zasięg w ataku)
#     "u_nas": sezony w Kobyłce, np. "2023/24–2026/27"
#     "kluby": poprzednie kluby od najnowszego – [("sezony", "klub"), ...]  (źródło: Volleybox, 12.11.2026)
#     None = brak danych (wiersz się nie pokazuje)
#   Kapitan: "kapitan": True
# ---------------------------------------------------------------------
KADRA = [
    # Rozgrywające
    {"druzyna": "seniorki", "numer": 7,  "imie": "Natalia",   "nazwisko": "Bielińska",       "pozycja": "Rozgrywająca", "zdjecie": "zawodniczki/natalia-bielinska.webp", "wzrost": 177, "zasieg": None, "u_nas": "2023/24–2024/25, 2026/27",
     "kluby": [("2025/26", "AZS UMCS Lublin"), ("2019/20–2022/23", "Nike Węgrów"), ("2017/18–2018/19", "WTS KDBS Włocławek"), ("2015/16–2016/17", "Nike Węgrów")]},
    {"druzyna": "seniorki", "numer": 20, "imie": "Zuzanna",   "nazwisko": "Kałkowska",       "pozycja": "Rozgrywająca", "zdjecie": "zawodniczki/zuzanna-kalkowska.webp", "wzrost": None, "zasieg": None, "u_nas": "2025/26–2026/27",
     "kluby": [("2024/25", "MUKS Krótka Mysiadło"), ("2020/21–2024/25", "UMKS MOS Wola / KSG Warszawa (juniorki)")]},
    # Atakujące
    {"druzyna": "seniorki", "numer": 14, "imie": "Nikola",    "nazwisko": "Gutowska",        "pozycja": "Atakująca",    "zdjecie": "zawodniczki/nikola-gutowska-mecz.webp", "wzrost": 180, "zasieg": None, "u_nas": "2025/26–2026/27",
     "kluby": [("2024/25", "LOS Nowy Dwór Mazowiecki"), ("2022/23–2023/24", "KS AZS AWF Warszawa"), ("2021/22", "Sparta Warszawa")]},
    {"druzyna": "seniorki", "numer": 17, "imie": "Natalia",   "nazwisko": "Dąbrowska",       "pozycja": "Atakująca",    "zdjecie": "zawodniczki/natalia-dabrowska-mecz.webp", "wzrost": 183, "zasieg": None, "u_nas": "2023/24–2026/27",
     "kluby": []},
    # Przyjmujące
    {"druzyna": "seniorki", "numer": 2,  "imie": "Julia",     "nazwisko": "Grzelak",         "pozycja": "Przyjmująca",  "zdjecie": "zawodniczki/julia-grzelak.webp", "wzrost": 180, "zasieg": None, "u_nas": "2026/27",
     "kluby": [("2025/26", "MUKS Krótka Mysiadło"), ("2023/24–2024/25", "KSG Warszawa"), ("2020/21–2022/23", "LOS Nowy Dwór Mazowiecki")]},
    {"druzyna": "seniorki", "numer": 6,  "imie": "Kamila",    "nazwisko": "Wrzosek",         "pozycja": "Przyjmująca",  "zdjecie": "zawodniczki/kamila-wrzosek-mecz.webp", "wzrost": None, "zasieg": None, "u_nas": "2025/26–2026/27",
     "kluby": []},
    {"druzyna": "seniorki", "numer": 10, "imie": "Kaja",      "nazwisko": "Klepacz",         "pozycja": "Przyjmująca",  "zdjecie": "zawodniczki/kaja-klepacz-mecz.webp", "wzrost": 178, "zasieg": None, "u_nas": "2024/25–2026/27",
     "kluby": [("2022/23–2023/24", "KS AZS AWF Warszawa"), ("2018/19–2021/22", "KSZO SMS Ostrowiec Świętokrzyski")]},
    {"druzyna": "seniorki", "numer": 21, "imie": "Matylda",   "nazwisko": "Woźny",           "pozycja": "Przyjmująca",  "zdjecie": "zawodniczki/matylda-wozny-mecz.webp", "wzrost": 180, "zasieg": None, "u_nas": "2026/27",
     "kluby": [("2023/24–2025/26", "LOS Nowy Dwór Mazowiecki"), ("2021/22–2022/23", "Jefferson College (USA)"), ("2019/20–2020/21", "Sparta Warszawa")]},
    # Środkowe
    {"druzyna": "seniorki", "numer": 11, "imie": "Natalia",   "nazwisko": "Pietruszkiewicz", "pozycja": "Środkowa",     "zdjecie": "zawodniczki/natalia-pietruszkiewicz-mecz.webp", "wzrost": None, "zasieg": None, "u_nas": "2025/26–2026/27",
     "kluby": [("2022/23–2023/24", "UKS Atena Warszawa (juniorki)")]},
    {"druzyna": "seniorki", "numer": 12, "imie": "Wiktoria",  "nazwisko": "Sztylko",         "pozycja": "Środkowa",     "zdjecie": "zawodniczki/wiktoria-sztylko.webp", "wzrost": None, "zasieg": None, "u_nas": "2025/26–2026/27",
     "kluby": [("2024/25", "AZS AWF Varsovia")]},
    {"druzyna": "seniorki", "numer": 22, "imie": "Adrianna",  "nazwisko": "Sitarska",        "pozycja": "Środkowa",     "zdjecie": "zawodniczki/adrianna-sitarska-mecz.webp", "wzrost": 186, "zasieg": None, "u_nas": "2026/27",
     "kluby": [("2025/26", "KSG Warszawa II")]},
    # Libero
    {"druzyna": "seniorki", "numer": 8,  "imie": "Klaudia",   "nazwisko": "Kucharska",       "pozycja": "Libero",       "zdjecie": "zawodniczki/klaudia-kucharska-mecz.webp", "kapitan": True, "wzrost": 170, "zasieg": None, "u_nas": "2023/24–2026/27",
     "kluby": [("2020/21–2022/23", "Nike Węgrów"), ("2014/15–2017/18", "Mazovia Warszawa"), ("2012/13–2015/16", "UMKS MOS Wola Warszawa (juniorki)")]},
    {"druzyna": "seniorki", "numer": 23, "imie": "Małgorzata", "nazwisko": "Czajka",         "pozycja": "Libero",       "zdjecie": "zawodniczki/malgorzata-czajka-mecz.webp", "wzrost": 168, "zasieg": None, "u_nas": "2023/24–2026/27",
     "kluby": []},
]

# Kolejność pozycji na stronie Drużyny
POZYCJE = ["Rozgrywająca", "Atakująca", "Przyjmująca", "Środkowa", "Libero"]

# Sztab szkoleniowy – DO UZUPEŁNIENIA. Pusta lista = sekcja „Sztab” się nie pokazuje.
#   Wzór: {"druzyna": "seniorki", "imie": "Jan", "nazwisko": "Kowalski", "funkcja": "Trener", "zdjecie": None},
SZTAB = [
]


# ---------------------------------------------------------------------
# 7. AKTUALNOŚCI
#   adres: krótka nazwa bez polskich znaków i spacji → aktualnosci/adres.html
#   tresc: zwykły tekst; pusta linia = nowy akapit
#   Najnowsze na górze strony układają się same (wg daty).
# ---------------------------------------------------------------------
NEWSY = [
    {
        "adres": "easy-wrap-sponsorem-tytularnym",
        "data": "2026-09-01",
        "kategoria": "Klub",
        "tytul": "Easy Wrap sponsorem tytularnym",
        "zajawka": "Easy Wrap jest sponsorem tytularnym drużyny seniorek w sezonie 2026/27.",
        "zdjecie": None,
        "tresc": """
Easy Wrap jest sponsorem tytularnym naszej drużyny seniorek w sezonie 2026/27.
Dlatego w rozgrywkach 2. ligi kobiet występujemy jako Easy Wrap Volley Kobyłka.

Dziękujemy za wsparcie!
""",
    },
]


# ---------------------------------------------------------------------
# 8. SPONSORZY  (poziom: "tytularny" / "strategiczny" / "partner")
#   prezentuje: nazwa sekcji, przy której pokaże się „prezentowane przez”:
#   "tabela", "kadra", "akademia", "terminarz" albo None
# ---------------------------------------------------------------------
#   logo: plik w img/sponsorzy/ (PNG/SVG/WebP), np. "sponsorzy/easy-wrap.webp" – dopóki brak, widać nazwę
#   poziom: "tytularny", "strategiczny", "techniczny" (partner techniczny) albo "partner"
SPONSORZY = {
    "easy-wrap":  {"nazwa": "Easy Wrap", "poziom": "tytularny", "logo": "sponsorzy/easy-wrap.webp", "www": "https://easywrap.pl", "prezentuje": None},
    "miasto":     {"nazwa": "Miasto Kobyłka", "poziom": "strategiczny", "logo": "sponsorzy/miasto.webp", "www": "https://kobylka.pl", "prezentuje": None},
    "pit-radwar": {"nazwa": "PIT-RADWAR", "poziom": "strategiczny", "logo": "sponsorzy/pit-radwar.webp", "www": "https://pitradwar.com", "prezentuje": None},
    "vexar":      {"nazwa": "VEXAR ATHLETIC", "poziom": "techniczny", "logo": "sponsorzy/vexar.webp", "www": None, "prezentuje": None},
    "dorol":      {"nazwa": "Dorol", "poziom": "partner", "logo": "sponsorzy/dorol.webp", "www": "https://dorol.pl", "prezentuje": None},
    "fhr":        {"nazwa": "FHR", "poziom": "partner", "logo": "sponsorzy/fhr.webp", "www": "https://fhr.com.pl", "prezentuje": None},
    "fortisgo":   {"nazwa": "fortisGO", "poziom": "partner", "logo": "sponsorzy/fortisgo.webp", "www": "https://fortisgo.com", "prezentuje": None},
    "impression": {"nazwa": "Impression Studio Reklamy", "poziom": "partner", "logo": "sponsorzy/impression-czarne.webp", "www": "https://impression4you.pl", "prezentuje": None},
    "kriva":      {"nazwa": "Kriva HiTech Beauty", "poziom": "partner", "logo": "sponsorzy/kriva.webp", "www": "https://kriva-hitechbeauty.pl/", "prezentuje": None},
    "racbus":     {"nazwa": "Racbus", "poziom": "partner", "logo": "sponsorzy/racbus.webp", "www": "https://racbus.pl", "prezentuje": None},
    "sp3":        {"nazwa": "SP nr 3 im. Karola Wojtyły w Kobyłce", "poziom": "partner", "logo": "sponsorzy/sp3.webp", "www": "https://sp3kobylka.pl", "prezentuje": None},
    "osir":       {"nazwa": "OSiR „Wicher” w Kobyłce", "poziom": "partner", "logo": "sponsorzy/osir.webp", "www": "https://www.facebook.com/p/OSiR-Wicher-w-Koby%C5%82ce-61577562620462/", "prezentuje": None},
    "osp":        {"nazwa": "OSP Kobyłka", "poziom": "partner", "logo": "sponsorzy/osp.webp", "www": "https://www.facebook.com/ospkobylka", "prezentuje": None},
    # Partner treningowy. Własnego profilu klubu w Kobyłce nie ma – link do profilu sieci na Facebooku (ten sam podaje xtremefitness.pl)
    "xtreme":     {"nazwa": "Xtreme Fitness Gyms Kobyłka", "poziom": "partner", "logo": "sponsorzy/xtreme-fitness.webp",
                   "www": "https://www.facebook.com/xfgkobylkaprzyjacielska", "prezentuje": None,
                   "opis": "Partner treningowy", "adres": "ul. Przyjacielska 47, Kobyłka (Smart Park)"},
}

# Byli sponsorzy – nie pokazują się nigdzie na stronie; nazwy służą tylko do wycinania
# starych list sponsorów z postów FB przeniesionych do aktualności.
BYLI_SPONSORZY = ["Fitness Klub ZDROFIT", "Zdrofit"]
# Inne zapisy nazw partnerów, jakie pojawiają się w postach FB (pomagają wyciąć listę sponsorów bez kreski)
NAZWY_PARTNEROW_W_POSTACH = ["Fizjoterapia i Kosmetologia", "Salon Okien i Drzwi", "Transport Osobowy",
                             "Studio Reklamy", "Xtreme Fitness Gyms", "OSiR Wicher w Kobyłce", "Radio FAMA Wołomin 94,7 FM", "PIT-RADWAR S.A."]

# Licznik wyświetleń w stopce (darmowy serwis Abacus, bez konta i bez cookies).
#   wlaczony: False – licznik znika ze strony.
#   klucz: zmiana nazwy = licznik od zera.
# Licznik wejść w stopce – liczy od zera każdego miesiąca (klucz „wejscia-RRRRMM”, ten sam co w statystykach).
# Wynik każdego miesiąca trafia do dziennika: dane/licznik.json i dane/dziennik-wejsc.csv (zakładka „Statystyki”).
LICZNIK = {"wlaczony": True, "przestrzen": "volleykobylka-pl", "klucz": "wejscia"}

# Zasięgi klubu (strona dla firm i strona główna) – dane z Meta Business Suite (aktualizować co kwartał)
ZASIEGI = {
    "okres": "grudzień 2025 – listopad 2026",
    "zrodlo": "Meta Business Suite",
    # Duża liczba na stronie dla firm i na głównej (suma wyświetleń FB + IG). Zmieniając dane, popraw oba pola.
    "lacznie": "868 tys.", "lacznie_liczba": 868, "lacznie_jednostka": " tys.",
    "lacznie_opis": "wyświetleń naszych treści na Facebooku i Instagramie w ciągu 12 miesięcy",
    "kanaly": "Facebook 546 tys. · Instagram 322 tys.",
    "obserwujacy": "2 400+",
    # Wydarzenia i kibice pokażą się na stronie dopiero, gdy klub poda sprawdzone liczby (None = ukryte).
    "wydarzenia": None,          # np. "12"
    "kibice_srednio": None,      # np. "150"
    "liczby": [
        ("546 tys.", "wyświetleń treści na Facebooku w 12 miesięcy"),
        ("322 tys.", "wyświetleń treści na Instagramie w 12 miesięcy"),
        ("2 400+", "obserwujących na Facebooku i Instagramie"),
        ("23 tys.", "wyświetleń najpopularniejszego posta sezonu"),
    ],
}

# Opinie o klubie w Google (Profil Firmy) – zaktualizuj liczbę i ocenę, gdy przybędzie opinii
OPINIE_GOOGLE = {
    "ocena": "5,0",
    "liczba": 5,
    "link": "https://www.google.com/maps?cid=16948559004742983537",   # wizytówka z opiniami
    "dodaj": "https://g.page/r/CXEfdBSeYDXrEBM/review",               # link „wystaw opinię”
}

# „Jak promujemy partnerów” – osiem form obecności marki (strona dla firm i skrót na stronie głównej).
#   foto: plik w img/ (zdjęcia i grafiki klubu), mock: "www" = makieta przeglądarki z logotypami partnerów,
#   etykieta: podpis na zdjęciu (pokazuje, gdzie pojawia się marka), kratka: miejsce na logo (propozycja, nie istniejący stan).
PROMOCJA = [
    {"tytul": "Social media", "foto": "posty/fb-druzyna-106a56cee0.webp",
     "alt": "Zawodniczki i trener Volley Kobyłka na wspólnym zdjęciu po meczu – kadr z posta klubu",
     "etykieta": "Oznaczenie partnera w poście",
     "opis": "Posty, rolki i relacje na Facebooku i Instagramie klubu. Oznaczamy w nich profile partnerów.",
     "krotko": "Oznaczenie profilu firmy w postach i relacjach na Facebooku i Instagramie klubu.",
     "korzysc": "Rozpoznawalność wśród osób śledzących klub. Najlepszy post sezonu miał 23 tys. wyświetleń."},
    {"tytul": "Grafiki meczowe", "foto": "grafiki/wynik-2026-11-21-3-1-mvp.webp",
     "alt": "Grafika z wynikiem meczu 2. ligi kobiet przygotowana przez klub",
     "etykieta": "Miejsce na logotypy partnerów meczu", "kadr": "center 47%",
     "opis": "Zapowiedzi, wyniki i podsumowania meczów w stałym stylu klubu, z miejscem na logotypy partnerów.",
     "krotko": "Zapowiedzi i wyniki meczów z miejscem na logotypy partnerów.",
     "korzysc": "Stała obecność marki przy każdym meczu sezonu."},
    {"tytul": "MVP meczu", "foto": "posty/fb-druzyna-f6f3c12935.webp",
     "alt": "Wręczenie nagrody MVP meczu zawodniczce Easy Wrap Volley Kobyłka w hali",
     "etykieta": "Nagroda MVP meczu z nazwą partnera",
     "opis": "Nagroda dla najlepszej zawodniczki meczu z nazwą partnera. Wręczamy ją w hali, a zdjęcie i post publikujemy po meczu.",
     "krotko": "Nagroda z nazwą firmy: wręczenie w hali, zdjęcie i post.",
     "korzysc": "Marka kojarzona z sukcesem zawodniczki. Nagroda fortisGO MVP to 14 publikacji i ponad 37 tys. wyświetleń."},
    {"tytul": "Relacje foto i video", "foto": "posty/fb-druzyna-8cb6a962a5.webp",
     "alt": "Kadr z rolki wideo klubu – trening siatkarek w hali",
     "etykieta": "Znak partnera w kadrze relacji", "pozycja": "gora",
     "opis": "Rolki i galerie zdjęć z meczów i treningów, publikowane na Facebooku i Instagramie klubu.",
     "krotko": "Marka partnera w rolkach i galeriach z meczów i treningów.",
     "korzysc": "Rolki mogą dotrzeć także do osób, które jeszcze nie obserwują klubu."},
    {"tytul": "Koszulki meczowe", "foto": "promocja/koszulki.webp",
     "alt": "Siatkarki Easy Wrap Volley Kobyłka w koszulkach meczowych z logotypami partnerów",
     "etykieta": "Logotypy partnerów na strojach",
     "opis": "Logotypy partnerów na strojach zawodniczek 2 ligi widać w hali, na zdjęciach i w relacjach z meczów.",
     "krotko": "Logo na strojach zawodniczek 2 ligi, na każdym zdjęciu z drużyną.",
     "korzysc": "Marka jest w kadrze przy każdym zdjęciu z drużyną."},
    {"tytul": "Hala", "foto": "posty/fb-druzyna-c2885ab04f.webp",
     "alt": "Hala PSP nr 3 w Kobyłce podczas wręczania nagrody MVP meczu",
     "etykieta": "Plansza partnera na telebimie",
     "opis": "Na meczach domowych w hali PSP nr 3 działa telebim: plansze partnerów trwają 15 sekund (trzej najważniejsi partnerzy) i 10 sekund (pozostali). Są też komunikaty spikera.",
     "krotko": "Telebim (15 i 10 sekund) oraz komunikaty spikera na meczach domowych.",
     "korzysc": "Kontakt z kibicami i rodzinami zawodniczek w trakcie meczu."},
    {"tytul": "Strona internetowa", "mock": "www",
     "alt": "Logotypy partnerów klubu na stronie volleykobylka.pl",
     "etykieta": "",
     "opis": "Logo partnera z linkiem do jego strony na volleykobylka.pl: na stronie głównej i na stronie dla firm.",
     "krotko": "Logo z linkiem do Twojej firmy na volleykobylka.pl.",
     "korzysc": "Stały link do strony firmy, widoczny przy każdej wizycie."},
    {"tytul": "Eventy klubowe", "foto": "posty/fb-akademia-9fc19734e4.webp",
     "alt": "Plakat naboru do Akademii Siatkówki Volley Kobyłka",
     "etykieta": "Miejsce na logo partnera wydarzenia", "kadr": "center 3%",
     "opis": "Dzień meczowy, nabór do Akademii Siatkówki i inne wydarzenia klubu. Partner wydarzenia może być na plakacie i w zapowiedziach.",
     "krotko": "Dzień meczowy, nabór do Akademii i inne wydarzenia klubu.",
     "korzysc": "Marka kojarzona z konkretnym wydarzeniem, także wśród rodzin dzieci z Akademii."},
]

# Poziomy współpracy (bez cen i pakietów). Wszystkie korzyści i działania są przykładowe – zakres ustala się w rozmowie.
POZIOMY_WSPOLPRACY = [
    {"nazwa": "Partner Główny", "dla": "Dla firmy, która chce być twarzą drużyny 2 ligi.",
     "korzysci": ["najwyższe miejsce w sekcji Partnerzy", "nazwa partnera przy nazwie drużyny", "obecność we wszystkich formach promocji"],
     "dzialania": ["logo na koszulkach meczowych", "plansza na telebimie w hali", "grafiki meczowe i MVP meczu"]},
    {"nazwa": "Partner Strategiczny", "dla": "Dla instytucji i firm, które rozwijają siatkówkę razem z klubem.",
     "korzysci": ["wyróżnione miejsce na stronie", "wspólne komunikaty z klubem"],
     "dzialania": ["wzmianki w mediach klubu", "logo na grafikach meczowych", "wspólne wydarzenie"]},
    {"nazwa": "Partner Klubu", "dla": "Dla firm lokalnych i regionalnych.",
     "korzysci": ["logo z linkiem do strony firmy", "widoczność w mediach społecznościowych"],
     "dzialania": ["plansza na telebimie", "podziękowania w postach", "MVP wybranego meczu"]},
    # Bez kontaktu partnera z dziećmi i rodzicami – tego klub nie oferuje.
    {"nazwa": "Partner Akademii", "dla": "Dla firm, które chcą wspierać rozwój siatkówki dzieci w Kobyłce.",
     "korzysci": ["marka kojarzona z rozwojem sportu dzieci w Kobyłce"],
     "dzialania": ["logo na materiałach naboru"]},
    {"nazwa": "Partner Wydarzeń", "dla": "Dla firm, które chcą połączyć markę z konkretnym wydarzeniem.",
     "korzysci": ["marka przy jednym wydarzeniu zamiast całego sezonu"],
     "dzialania": ["dzień meczowy", "turniej lub spotkanie klubowe", "nagroda w wybranym meczu"]},
]

# „Jak wygląda rozmowa” – trzy kroki obok formularza.
KROKI_WSPOLPRACY = [
    ("Zostawiają Państwo dane", "Zajmuje to około minuty."),
    ("Odezwiemy się", "W ciągu 24 godzin roboczych – telefonem albo e-mailem."),
    ("Rozmawiamy o celach firmy", "I dobieramy formy współpracy do Państwa potrzeb."),
]

# biznes.html – opinie partnerów. Sekcja pojawi się dopiero, gdy wpiszesz co najmniej jedną opinię z "zgoda": True.
#   Wzór: {"cytat": "…", "osoba": "Jan Kowalski", "rola": "właściciel", "firma": "Nazwa firmy", "zgoda": True},
OPINIE_PARTNEROW = [
]

# Pakiet „Partner meczu” – jeden mecz domowy. Pokazywany na biznes.html#partner-meczu (przycisk na stronie głównej).
PARTNER_MECZU = {
    "cena": "2 000 zł",
    "za": "brutto za jeden mecz domowy",
    "korzysci": [
        ("„Mecz prezentuje…”", "Nazwa Twojej firmy w zapowiedzi meczu, w hali i na grafikach meczowych."),
        ("Logo w jinglach na telebimie", "Logo Twojej firmy we wszystkich jinglach na telebimie w hali: po udanym bloku, po udanym ataku i po asie serwisowym."),
        ("Nagroda MVP meczu", "Twoja firma wręcza nagrodę najlepszej zawodniczce meczu, a my publikujemy zdjęcie i post."),
        ("Posty na Facebooku i Instagramie", "Oznaczenie firmy w zapowiedzi i w relacji z meczu."),
    ],
}

# Adres, na który trafiają zgłoszenia z przycisków „partner meczu” i „partner Akademii” (formularze FormSubmit).
#   Przy pierwszym zgłoszeniu na nowy adres FormSubmit wyśle tam e-mail z prośbą o aktywację – trzeba kliknąć link.
EMAIL_PARTNERZY = "mosur@volleykobylka.pl"

# Strona partner-akademii.html – „Dołącz do nas jako partner Akademii”
PARTNER_AKADEMII = {
    "wstep": ("Szukamy firm, które chcą razem z nami rozwijać siatkówkę dzieci w Kobyłce. "
              "Interesuje nas zarówno współpraca finansowa, jak i barterowa. Szczegóły ustalimy wspólnie."),
    "formy": [
        ("Współpraca finansowa", "Wsparcie finansowe zajęć Akademii, sprzętu, turniejów i wyjazdów dzieci."),
        ("Współpraca barterowa", "Produkty lub usługi zamiast pieniędzy – np. sprzęt, odzież, nagrody, transport, druk, usługi dla klubu."),
    ],
}

# Analityka (GA4, Meta Pixel). None = wyłączone. Skrypty ładują się dopiero po zgodzie odwiedzającego (baner cookies).
ANALITYKA = {
    "ga4": None,          # np. "G-XXXXXXXXXX"
    "meta_pixel": None,   # np. "123456789012345"
}

# Ramka o uldze sponsoringowej (CSR) na biznes.html
ULGA_SPONSORINGOWA = {
    "tytul": "Ulga sponsoringowa: rozlicz 150% kosztu",
    "tekst": ("Przedsiębiorca, który współfinansuje działalność sportową klubu i w zamian otrzymuje promocję swojej marki, może zaliczyć wydatek do kosztów uzyskania przychodu (100%) "
              "i dodatkowo odliczyć 50% tej kwoty od podstawy opodatkowania w ramach ulgi sponsoringowej (art. 26ha ustawy o PIT, "
              "art. 18ee ustawy o CIT). Łącznie to 150% poniesionego kosztu."),
    "zastrzezenie": "Warunki skorzystania z ulgi potwierdź ze swoim księgowym lub doradcą podatkowym.",
}

# Zdjęcia w kaflach strony głównej (ścieżki w img/). None = kafel z kolorem i logo zamiast zdjęcia.
# Zdjęcie Akademii dodaj dopiero po zebraniu zgód rodziców na publikację wizerunku dzieci.
STRONA_GLOWNA = {
    "foto_akademia": None,
    "foto_druzyna": "strona-glowna/druzyna.webp",
}

# ---------------------------------------------------------------------
# STRONA GŁÓWNA volleykobylka.pl (wariant C) – teksty i dane.
#   Sekcje, w których nie ma jeszcze prawdziwych danych (kamienie milowe, opinie), nie pokazują się na stronie.
# ---------------------------------------------------------------------
STRONA_GLOWNA_C = {
    "foto": "strona-glowna/druzyna.webp",          # zdjęcie w hero; wspólne zdjęcie z dziewczynkami z Akademii – dopiero po zgodach rodziców
    "foto_alt": "Zawodniczki Easy Wrap Volley Kobyłka w hali po meczu 2. ligi kobiet",
    "nad": "2 Liga Kobiet i Akademia Siatkówki",
    "opis": "Rozwijamy siatkówkę kobiet od pierwszego treningu aż do 2 ligi.",
    # Pasek Akademii pod liczbami
    "akademia_nad": "Akademia Siatkówki · klasy 3–6",
    "akademia_tytul": "Każda z nich zaczynała od pierwszego treningu",
    "akademia_opis": "Wtorki i czwartki 16:15 · hala PSP nr 3 w Kobyłce · trenerka z 2 ligi · pierwszy trening bezpłatny",
    # Sekcja „Porozmawiajmy o współpracy”: ile czasu klub obiecuje na odpowiedź. None = bez obietnicy czasu.
    #   Wpisz np. "w ciągu 24 godzin roboczych" dopiero, gdy klub na pewno da radę tego dotrzymać.
    "odpowiedz_firmom": "w ciągu 24 godzin roboczych",     # na zgłoszenia odpowiada Prezes klubu
    "wspolpraca_punkty": [
        "15 minut rozmowy, bez zobowiązań",
        "zaproszenie na mecz domowy w Kobyłce",
        "formy współpracy dopasowane do celów firmy",
    ],
}

# Liczby zasięgu na stronie głównej (te same dane co ZASIEGI – aktualizować razem)
ZASIEGI_GLOWNA = {
    "lacznie": ZASIEGI["lacznie"],
    "opis": ZASIEGI["lacznie_opis"],
    "lista": [("Facebook", "546 tys."), ("Instagram", "322 tys."), ("Obserwujący", ZASIEGI["obserwujacy"]),
              ("Najlepszy post sezonu", "23 tys.")],
}

# Kamienie milowe klubu. Pokazują się tylko wpisy z wpisanym rokiem ("rok": None = jeszcze do potwierdzenia przez klub),
# a cała sekcja – gdy jest ich co najmniej 3. Zdjęcie: plik w img/ (opcjonalnie).
KAMIENIE_MILOWE = [
    {"rok": "2021", "tytul": "Powstaje Klub Sportowy Volley", "opis": "Grupa pasjonatów zakłada klub siatkarski w Kobyłce.", "foto": None},
    {"rok": None, "tytul": "Awans do 2 ligi kobiet", "opis": "Drużyna wchodzi na szczebel centralny PZPS.", "foto": None},
    {"rok": None, "tytul": "Easy Wrap partnerem głównym", "opis": "Drużyna gra jako Easy Wrap Volley Kobyłka.", "foto": None},
    {"rok": None, "tytul": "Start Akademii Siatkówki", "opis": "Pierwsze treningi dziewczynek z klas 3–6.", "foto": None},
    {"rok": None, "tytul": "Pierwszy obóz sportowy", "opis": "Obozy zimowe i letnie dla dzieci i młodzieży.", "foto": None},
]

# Opinie rodziców i zawodniczek na stronie głównej. Sekcja pojawi się dopiero po wpisaniu prawdziwej opinii ze zgodą.
#   Wzór: {"cytat": "…", "kto": "Anna", "info": "mama Zosi (10 lat), trenuje od września 2025", "foto": None, "zgoda": True},
#   "foto": plik w img/ – tylko za pisemną zgodą rodzica; bez zdjęcia pokaże się inicjał.
OPINIE_GLOWNA = [
]

SPONSORZY_TEKST = ("Wspierasz lokalny sport? Pokaż swoją markę na meczach 2. ligi, "
                   "w mediach klubu i na koszulkach Akademii. Zostaw kontakt – oddzwonimy i umówimy krótką rozmowę.")


# ---------------------------------------------------------------------
# 9. KALENDARIUM – wydarzenia (mecze i treningi dodają się same)
#   typ: "wydarzenie" (inne typy: mecze z MECZE i związku, treningi z AKADEMIA)
# ---------------------------------------------------------------------
#   Wzór: {"data": "2026-12-20", "godzina": "17:00", "tytul": "Wigilia klubowa", "miejsce": "Hala przy PSP nr 3"},
WYDARZENIA = [
]


# ---------------------------------------------------------------------
# 10. AKADEMIA SIATKÓWKI VOLLEY
# ---------------------------------------------------------------------
AKADEMIA = {
    # Akademia ma na stronie własną część (akademia.html): własne logo, menu i stopkę – tylko Facebook.
    "nazwa": "Akademia Siatkówki Volley",
    "logo": "akademia/logo.webp",               # logo z profilu Akademii na Facebooku
    "facebook": "https://www.facebook.com/profile.php?id=100087224682607",
    # Koordynator projektu – kontakt w sekcji „Kontakt”. Puste pola się nie pokazują.
    "koordynator": {"imie": None, "rola": "Koordynator Akademii", "telefon": "501 458 966",
                    "email": "akademia@volleykobylka.pl"},
    "haslo": "Pierwsze odbicie. Pierwszy punkt. Pierwsza drużyna.",
    "opis": "Treningi siatkówki dla dzieci – dziewcząt z klas 3–6 szkoły podstawowej – we wtorki i czwartki, 16:15–17:45, "
            "w hali przy PSP nr 3 w Kobyłce, ul. Załuskiego 57.",
    # Cennik i najważniejsze zasady – pokazują się w pierwszym ekranie strony Akademii
    "cennik": [
        {"co": "2 treningi w tygodniu", "cena": "180 zł / mies."},
        {"co": "1 trening w tygodniu", "cena": "130 zł / mies."},
    ],
    "fakty": ["Dla dziewcząt z klas 3–6 SP", "Wtorki i czwartki 16:15–17:45", "Trening trwa 90 minut",
              "Darmowy trening próbny po zapisie"],
    # Które klasy trafiają do której grupy (sekcja „Sprawdź grupę dla córki”); "nazwa" = "grupa" z harmonogramu
    "grupy_klasy": [
        {"klasy": [3, 4, 5, 6], "nazwa": "Dziewczęta, klasy 3–6 SP"},
    ],
    "formularz_google": "https://forms.gle/Wux1GhVqWcNHwuXZ6",   # stary formularz – używany tylko, gdy "zapis_email" = None
    # Formularz zapisu na trening próbny – NA STRONIE (5 pól, bez Google Forms). Zgłoszenie przychodzi e-mailem
    # na ten adres przez darmowy serwis FormSubmit (formsubmit.co). Przy PIERWSZYM zgłoszeniu FormSubmit wyśle
    # na ten adres wiadomość „Action required: Activate Form” – trzeba raz kliknąć „Activate Form”.
    "zapis_email": "akademia@volleykobylka.pl",
    "cta": "Umów bezpłatny trening próbny",      # jeden napis na wszystkich przyciskach zapisu
    # Strony lokalne (SEO): siatkowka-dla-dzieci-<adres>.html – teksty w build.py (ak_strony_lokalne)
    "strony_lokalne": ["kobylka", "wolomin", "marki", "zielonka", "radzymin"],
    "zdjecie": None,            # zdjęcie do nagłówka, np. "akademia/hero.webp"
    # Grupy – DO UZUPEŁNIENIA. Pusta lista = sekcja się nie pokazuje.
    #   Wzór: {"nazwa": "Mini Volley", "wiek": "7–10 lat", "opis": "Zabawa z piłką i pierwsze odbicia."},
    "grupy": [
    ],
    # Trenerzy – DO UZUPEŁNIENIA. Pusta lista = sekcja się nie pokazuje.
    #   Wzór: {"imie": "Jan", "nazwisko": "Kowalski", "rola": "Trener", "opis": "Trener II klasy.", "zdjecie": None},
    #   Jeśli osoba gra w pierwszej drużynie, pod opisem pojawi się link do jej profilu.
    "trenerzy": [
        {"imie": "Natalia", "nazwisko": "Bielińska", "rola": "Prowadzi zajęcia Akademii",
         "opis": "Na co dzień rozgrywająca Easy Wrap Volley Kobyłka w 2. lidze kobiet. Wcześniej grała m.in. "
                 "w AZS UMCS Lublin, Nike Węgrów i WTS KDBS Włocławek. Na treningach przekazuje dziewczynkom to, "
                 "czego sama nauczyła się na parkiecie.",
         "zdjecie": "zawodniczki/natalia-bielinska.webp"},
    ],
    # Harmonogram treningów – pojawi się też w kalendarium (w okresie sezonu)
    "sezon_od": "2026-09-01",
    "sezon_do": "2027-06-20",
    "dni_wolne": ["2026-11-11", "2026-12-24", "2026-12-25", "2026-12-26", "2026-12-31", "2027-01-01", "2027-01-06"],
    # Harmonogram – DO UZUPEŁNIENIA. Pusta lista = sekcja się nie pokazuje.
    #   Wzór: {"grupa": "Mini Volley", "dzien": "poniedziałek", "od": "16:00", "do": "17:30", "hala": "Hala przy PSP nr 3"},
    "harmonogram": [
        {"grupa": "Dziewczęta, klasy 3–6 SP", "dzien": "wtorek", "od": "16:15", "do": "17:45", "hala": "Hala przy PSP nr 3 w Kobyłce, ul. Załuskiego 57"},
        {"grupa": "Dziewczęta, klasy 3–6 SP", "dzien": "czwartek", "od": "16:15", "do": "17:45", "hala": "Hala przy PSP nr 3 w Kobyłce, ul. Załuskiego 57"},
    ],
    "ochrona_maloletnich": {
        "tekst": "Klub stosuje Standardy Ochrony Małoletnich. Każda osoba pracująca z dziećmi "
                 "ma aktualne zaświadczenie o niekaralności i jest sprawdzona w Rejestrze Sprawców "
                 "Przestępstw na Tle Seksualnym. Masz wątpliwości lub niepokoi Cię czyjeś zachowanie? "
                 "Napisz do osoby odpowiedzialnej za standardy.",
        "dokument": "dokumenty/standardy-ochrony-maloletnich.pdf",   # pełna wersja (w folderze img/)
        # Wersja skrócona dla dzieci (wymóg ustawy) – prostym językiem, na podstawie Standardów Klubu
        "dla_dzieci": [
            "Każdy w Klubie traktuje Cię z szacunkiem. Nikt nie może Cię bić, popychać, wyzywać, ośmieszać ani na Ciebie krzyczeć (chyba że ostrzega przed niebezpieczeństwem).",
            "Trener może Cię dotknąć tylko wtedy, gdy pomaga w ćwiczeniu lub poprawia ułożenie ciała – zawsze jawnie. Jeśli coś jest dla Ciebie nieprzyjemne, masz prawo powiedzieć „nie”.",
            "Trenerzy nie spotykają się z Tobą prywatnie i nie zapraszają Cię do domu. Rozmawiamy na treningach i w hali.",
            "Twoje zdjęcia i informacje o Tobie są chronione – publikujemy je tylko za zgodą rodzica.",
        ],
        "osoba_kontaktowa": "kontakt@volleykobylka.pl",
    },
}


# ---------------------------------------------------------------------
# 11. SKLEP (bez płatności – przycisk „Zamów” otwiera e-mail)
# ---------------------------------------------------------------------
SKLEP = {
    "jak_zamowic": "Napisz do nas z nazwą produktu i rozmiarem. Odbiór na meczu u siebie.",
    "formularz_google": None,
    # Produkty – DO UZUPEŁNIENIA. Pusta lista = sklep znika z menu i strony głównej.
    #   Wzór: {"nazwa": "Koszulka kibica 2026/27", "cena": "89 zł", "rozmiary": "XS–XXL", "zdjecie": None, "dostepny": True},
    "produkty": [
    ],
}


# ---------------------------------------------------------------------
# 12. GALERIA
#   Zdjęcia wrzuć do img/galeria/<folder>/ – strona sama je znajdzie.
# ---------------------------------------------------------------------
#   Galeria znika z menu, dopóki żaden album nie ma zdjęć.
#   Wzór: {"tytul": "ŁKS AZS UMED Łódź – Easy Wrap Volley", "data": "2026-10-17", "folder": "2026-10-17-lodz"},
GALERIA = [
]


# ---------------------------------------------------------------------
# 13. O KLUBIE
# ---------------------------------------------------------------------
O_KLUBIE = {
    "historia": """
Klub Sportowy Volley z Kobyłki powstał w 2021 roku. Skupiamy się na szkoleniu młodzieży,
wspieraniu zawodniczek i udziale w rozgrywkach seniorskich.

Nasza pierwsza drużyna gra w 2. lidze kobiet jako Easy Wrap Volley Kobyłka.
Szkolimy dziewczęta w Akademii Siatkówki Volley i organizujemy obozy sportowe.
""",
    # Pasek sukcesów – DO UZUPEŁNIENIA. Pusta lista = pasek się nie pokazuje.
    #   Wzór: {"rok": 2025, "opis": "Awans do 2. ligi"},
    "trofea": [
    ],
    "wartosci": ["Zaangażowanie", "Pasja", "Determinacja", "Ambicja"],
}


# ---------------------------------------------------------------------
# 14. KONTAKT
# ---------------------------------------------------------------------
KONTAKT = {
    "osoby": [
        {"rola": "Sprawy klubu i współpraca z firmami", "imie": None, "email": "kontakt@volleykobylka.pl"},
        {"rola": "Zapisy do Akademii", "imie": None, "email": "akademia@volleykobylka.pl"},
    ],
    "formularz_google": None,
}


# ---------------------------------------------------------------------
# POZNAJ NAS – odpowiedzi zawodniczek na 10 pytań
#   Wpisz odpowiedź w cudzysłowie, w tej samej kolejności co PYTANIA.
#   Puste "" = pytanie pominięte. Zawodniczka dostaje swoją stronę „Poznaj mnie”,
#   gdy ma co najmniej 3 odpowiedzi. Na stronie głównej losuje się jedna odpowiedź.
# ---------------------------------------------------------------------
PYTANIA = [
    "Od ilu lat grasz w siatkówkę i jak to się zaczęło?",
    "Twoje ulubione zagranie na boisku?",
    "Masz jakiś rytuał albo przesąd przed meczem?",
    "Jaka piosenka nakręca Cię przed meczem?",
    "Najlepszy mecz albo moment w Twojej siatkarskiej karierze?",
    "Siatkarka lub siatkarz, na których się wzorujesz?",
    "Kto w drużynie jest największym żartownisiem?",
    "Co robisz, kiedy nie grasz w siatkówkę?",
    "Jedno słowo, które opisuje naszą drużynę?",
    "Co chcesz powiedzieć kibicom przed kolejnym meczem?",
]

POZNAJ = {
    "Natalia Bielińska": [
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
    ],
    "Zuzanna Kałkowska": [
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
    ],
    "Nikola Gutowska": [
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
    ],
    "Natalia Dąbrowska": [
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
    ],
    "Julia Grzelak": [
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
    ],
    "Kamila Wrzosek": [
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
    ],
    "Kaja Klepacz": [
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
    ],
    "Matylda Woźny": [
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
    ],
    "Natalia Pietruszkiewicz": [
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
    ],
    "Wiktoria Sztylko": [
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
    ],
    "Adrianna Sitarska": [
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
    ],
    "Klaudia Kucharska": [
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
    ],
    "Małgorzata Czajka": [
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "",
    ],
}
