"""Accès au guide enrichi (data/guide.json) : fiches des villes, sites, plats, festivals, conseils nationaux, distances routières."""
from __future__ import annotations

import json
import re
from functools import lru_cache

from rapidfuzz import fuzz

from ..config import ROOT
from ..nlu.embeddings import normalize

EMPTY = {"cities": {}, "dishes": [], "events": [], "country": {}, "roads": {}}
RAIL = {"casablanca", "rabat", "marrakech", "fes", "tanger", "meknes", "oujda", "asilah", "el-jadida"}   # villes desservies par l'ONCF
HIGH_SPEED = {"tanger", "rabat", "casablanca"}                                                             # ligne Al Boraq


@lru_cache(maxsize=1)
def data() -> dict:
    f = ROOT / "data" / "guide.json"
    return json.loads(f.read_text("utf8")) if f.exists() else EMPTY


def city(slug: str | None) -> dict | None:
    return data()["cities"].get(slug or "")


def norm(text: str) -> str:
    return re.sub(r"[^a-z0-9']+", " ", normalize(text).replace("’", "'")).strip()


def _alias_in(text: str, aliases: list[str]) -> int:
    """Longueur du plus long alias présent (mots entiers), 0 sinon."""
    t = f" {text} ".replace("'", " ' ")
    t = re.sub(r"\s+", " ", t)
    best = 0
    for a in aliases:
        k = re.sub(r"\s+", " ", f" {norm(a)} ".replace("'", " ' "))
        if len(k) > 5 and k in t:
            best = max(best, len(k))
    return best


def _fuzzy_in(text: str, aliases: list[str]) -> int:
    words = text.split()
    best = 0
    for a in aliases:
        a = norm(a)
        n = len(a.split())
        if len(a) < 7:
            continue
        for i in range(len(words) - n + 1):
            w = words[i:i + n]
            if fuzz.ratio(" ".join(w), a) >= 86 and all(fuzz.ratio(x, y) >= 60 for x, y in zip(w, a.split())):
                best = max(best, len(a))
    return best


def _find(items, text: str, key) -> object | None:
    n = norm(text)
    for finder in (_alias_in, _fuzzy_in):
        hits = [(finder(n, it["aliases"]), key(it), -i) for i, it in enumerate(items)]
        hits = [h for h in hits if h[0]]
        if hits:
            return items[-max(hits)[2]]
    return None


@lru_cache(maxsize=1)
def _all_sites() -> list[dict]:
    return [{**s, "city": slug} for slug, c in data()["cities"].items() for s in c["sites"]]


def find_site(text: str, prefer: str | None = None) -> dict | None:
    """Site cité dans la phrase. Un nom porté par deux villes (« zoo », « Agdal ») est cherché d'abord dans la ville en cours."""
    return _find(_all_sites(), text, lambda s: s["city"] == prefer)


def find_dish(text: str) -> dict | None:
    return _find(data()["dishes"], text, lambda _: 0)


def find_event(text: str) -> dict | None:
    return _find(data()["events"], text, lambda _: 0)


def events_of(slug: str) -> list[dict]:
    return [e for e in data()["events"] if e["city"] == slug]


def country_topic(text: str) -> str | None:
    """Clé de la fiche nationale dont un mot-clé apparaît dans la phrase (mot-clé le plus long d'abord)."""
    t = f" {norm(text)} ".replace("'", " ")
    hits = [(len(k), key) for key, v in data()["country"].items() for k in v["keywords"] if f" {norm(k)} ".replace("'", " ") in t]
    return max(hits)[1] if hits else None


def road(a: str, b: str) -> tuple[int, int] | None:
    """(km, minutes) par la route entre deux villes, sinon None."""
    r = data()["roads"]
    v = r.get(f"{a}|{b}") or r.get(f"{b}|{a}")
    return (v[0], v[1]) if v else None


def short(desc: str | None, limit: int = 170) -> str:
    """Première phrase d'une description, coupée proprement."""
    if not desc:
        return ""
    parts = re.split(r"(?<=[.!?])\s+(?=[A-ZÀ-Ý«])", desc)
    s = parts[0]
    m = re.match(r"^[^.]{3,130}?\s(?:est|sont|était) ((?:une?|des|les?|la) [^.]+\.?)$|^[^.]{3,130}?\s(?:est|sont|était) (l'[^.]+\.?)$", s)
    if m:                                                      # « Le palais X est un palais… » -> « Un palais… » (le nom est déjà affiché)
        s = m.group(1) or m.group(2)
        s = s[:1].upper() + s[1:]
    s = re.sub(r",? (?:situé|située)s? à [A-ZÉ][\w-]+(?:,| au|\s*\()? ?Maroc\)?|(?: à [A-ZÉ][\w-]+)?(?:,| au) Maroc(?=[.,])", "", s)
    s = re.sub(r"\s*,+\s*([.,])", r"\1", s)
    if len(s) < 75 and len(parts) > 1:                         # première phrase trop vague : on ajoute la suivante
        s = f"{s.rstrip('.')}. {parts[1]}"
    if len(s) <= limit:
        return s
    cut = s[:limit]
    return (cut[:cut.rfind(",")] if cut.rfind(",") > limit * 0.55 else cut.rsplit(" ", 1)[0]).rstrip(" ,;:") + "…"
