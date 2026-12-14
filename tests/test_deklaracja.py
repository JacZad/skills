# /// script
# requires-python = ">=3.10"
# dependencies = ["jinja2>=3.1", "pyyaml>=6"]
# ///
"""Testy regresji skilla deklaracja-dostepnosci: uv run tests/test_deklaracja.py"""

import copy
import datetime as dt
import importlib.util
import re
import sys
import unittest
from pathlib import Path

import yaml

sys.dont_write_bytecode = True
SKILL = Path(__file__).resolve().parent.parent / "skills" / "deklaracja-dostepnosci"
DZIS = dt.date(2026, 12, 5)


def modul(nazwa):
    spec = importlib.util.spec_from_file_location(nazwa, SKILL / "scripts" / f"{nazwa}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


gen, kontrola = modul("generuj"), modul("sprawdz_deklaracje")
PRZYKLAD = yaml.safe_load((SKILL / "assets" / "dane-przyklad.yaml").read_text(encoding="utf-8"))


def generuj(zmien=lambda d: None):
    d = copy.deepcopy(PRZYKLAD)
    zmien(d)
    bledy = []
    dane = gen.sprawdz(d, gen.SCHEMAT, "dane", bledy)
    uwagi = []
    if not bledy:
        bledy, uwagi = gen.reguly(dane, DZIS)
    return (None if bledy else gen.renderuj(dane)), bledy, uwagi


def bledy(html):
    return kontrola.sprawdz(html, DZIS)[0]


def pelna(d):
    d["stan"] = "pelna"
    del d["niedostepne"]


class Kontrola(unittest.TestCase):
    def setUp(self):
        self.html = generuj()[0]

    def ma(self, lista, fragment):
        self.assertTrue(any(fragment in b for b in lista), f"brak '{fragment}' w {lista}")

    def test_wzorzec_bez_bledow(self):
        self.assertEqual(bledy(self.html), [])

    def test_powod_niezgodny_z_grupami(self):
        for zly in ("wyłączeń", "niezgodności"):
            html = self.html.replace("z powodu niezgodności i wyłączeń", f"z powodu {zly}")
            self.ma(bledy(html), "powód")

    def test_pelna_z_grupa_bez_naglowka_nadrzednego(self):
        html = generuj(pelna)[0]
        for grupa in kontrola.GRUPY:
            zle = html.replace("<h2>Przygotowanie", f"<h3>{grupa}</h3><p>x</p>\n<h2>Przygotowanie")
            self.ma(bledy(zle), "w pełni zgodna")

    def test_termin_przegladu_gdy_cms_usunal_time(self):
        html = re.sub(r'<li>Data ostatniego przeglądu.*?</li>\n', "", self.html)
        html = re.sub(r'<time id="a11y-data-sporzadzenie"[^>]*>.*?</time>',
                      '<span id="a11y-data-sporzadzenie">1 stycznia 2025 r.</span>', html)
        self.ma(bledy(html), "znaczniku time")
        self.ma(bledy(html), "31 marca 2026")

    def test_ukryte_tresci_sa_pomijane(self):
        for atrybut in ("hidden", 'aria-hidden="true"', 'style="color:red; display: none"'):
            stare = (f'<div {atrybut}><h2>Pozostałe informacje</h2>'
                     '<p id="a11y-status">stare</p><br><p>stare</p></div>\n')
            wynik, uwagi = kontrola.sprawdz(stare + self.html, DZIS)
            self.assertEqual(wynik, [], atrybut)
            self.ma(uwagi, "ukryt")

    def test_ukryty_termin_nie_zalicza_wymogu(self):
        html = self.html.replace("w ciągu 7 dni", "w terminie") + "<p hidden>7 dni</p>"
        self.ma(bledy(html), "7 dni")

    def test_komunikaty_wskazuja_roznice(self):
        html = self.html.replace("zgodnie z ustawą z dnia", "zgodnie z przepisami ustawy z dnia")
        html = html.replace("z powodu niezgodności i wyłączeń", "z powodu niezgodności lub wyłączeń")
        b = bledy(html)
        self.ma(b, "'przepisami ustawy' zamiast 'ustawą'")
        self.ma(b, "'lub' zamiast 'i'")

    def test_dodatkowe_zdanie_wstepu_nie_jest_roznica(self):
        html = self.html.replace("zgodnie z ustawą z dnia", "zgodnie z przepisami ustawy z dnia")
        html = re.sub(r"(podmiotów publicznych\.)(</p>)", r"\1 Dotyczy strony x.pl.\2", html, count=1)
        self.assertFalse(any("zbędne" in x for x in bledy(html) if "a11y-wstep" in x), bledy(html))

    def test_niepelna_i_inna_data(self):
        niepelna = re.sub(r'(id="a11y-data-publikacja"[^>]*>)\d+ ', r"\1", self.html)
        self.ma(bledy(niepelna), "niepełna")
        inna = re.sub(r'(id="a11y-data-publikacja"[^>]*>[^<]*?)\d{4}', r"\g<1>2017", self.html)
        self.ma(bledy(inna), "różni się od datetime")

    def test_poziom_naglowka_wzgledem_tytulu(self):
        html = self.html.replace("<h2>Skróty klawiszowe</h2>", "<h3>Skróty klawiszowe</h3>")
        if html == self.html:
            self.skipTest("przykład nie ma skrótów klawiszowych")
        self.ma(bledy(html), "tytuł deklaracji jest w h1")
        przesuniete = re.sub(r"<(/?)h([1-5])>", lambda m: f"<{m[1]}h{int(m[2]) + 1}>", self.html)
        self.assertEqual(bledy(przesuniete), [])

    def test_tresc_poza_pusta_sekcja(self):
        html = re.sub(r'(<section id="a11y-architektura">\s*<h\d>[^<]*</h\d>)(.*?)(</section>)',
                      r"\1\3\2", self.html, count=1, flags=re.S)
        html = re.sub(r'(<section id="a11y-komunikacja">\s*<h\d>[^<]*</h\d>)\s*(<p>[^<]*migow[^<]*</p>)',
                      r"\2\1", html, count=1)
        b, u = kontrola.sprawdz(html, DZIS)
        self.ma(b, "a11y-architektura: sekcja ma tylko nagłówek")
        self.ma(b, "tłumaczu języka migowego jest poza sekcją")
        self.ma(u, "tekst poza nimi")

    def test_duplikat_daje_jeden_blad(self):
        html = self.html + '<p id="a11y-status">inna treść</p>'
        self.assertEqual(len(bledy(html)), 1, bledy(html))


class Generator(unittest.TestCase):
    def test_zalegly_przeglad_jest_bledem_w_obu_narzedziach(self):
        def stare(d):
            del d["daty"]["przeglad"]
        html, b, _ = generuj(stare)
        self.assertIsNone(html)
        self.assertTrue(any("31 marca" in x for x in b))

    def test_brak_obejscia_daje_uwage(self):
        def bez(d):
            del d["niedostepne"]["niezgodnosci"][0]["alternatywa"]
        html, b, uwagi = generuj(bez)
        self.assertEqual(b, [])
        self.assertTrue(any("brak obejścia" in u for u in uwagi), uwagi)
        self.assertFalse(any("obejścia" in u for u in generuj()[2]))

    def test_pelna_wymaga_raportu_albo_potwierdzenia(self):
        def bez(d):
            pelna(d)
            del d["ocena"]["raport"]
        self.assertIsNone(generuj(bez)[0])

        def potwierdzona(d):
            bez(d)
            d["ocena"]["potwierdzona"] = True
        self.assertIsNotNone(generuj(potwierdzona)[0])

    def test_przecinek_bez_cudzyslowu(self):
        d = yaml.safe_load("siedziba: Urząd, ul. Przykładowa 10")
        self.assertEqual(d, {"siedziba": "Urząd, ul. Przykładowa 10"})


if __name__ == "__main__":
    unittest.main()
