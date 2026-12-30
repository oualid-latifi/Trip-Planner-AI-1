"""Guide enrichi : documente les sites, plats et festivals de guide_src.py avec Wikipédia -> data/guide.json.

Usage : python -m data_pipeline.guide      (réponses en cache dans data/raw/_guide/)
Un article introuvable est ignoré : aucune description n'est inventée. Distances routières : OSRM (OpenStreetMap).
"""
from __future__ import annotations

import hashlib
import json
import re
import time
from datetime import date
from functools import lru_cache

import httpx
from rapidfuzz import fuzz

from app.nlu.embeddings import normalize
from .collect import RAW, ROOT, UA, slugify
from .guide_src import CITIES, COUNTRY, DISHES, EVENTS, MANUAL, MAP_NAMES, MAP_POINTS, SITES

OUT = ROOT / "data" / "guide.json"
CACHE = RAW / "_guide"


def _get(client, url, params=None):
    f = CACHE / (hashlib.sha1((url + json.dumps(params or {}, sort_keys=True)).encode()).hexdigest() + ".json")
    if f.exists():
        return json.loads(f.read_text("utf8"))
    for i in range(4):
        try:
            r = client.get(url, params=params, timeout=40)
            if r.status_code == 200:
                CACHE.mkdir(parents=True, exist_ok=True)
                f.write_text(r.text, "utf8")
                time.sleep(1.2 if "nominatim" in url else 2)
                return r.json()
            if r.status_code == 429:                       # trop de requêtes : on respecte le délai demandé
                time.sleep(min(120, int(r.headers.get("retry-after") or 45)))
                continue
        except (httpx.HTTPError, ValueError):
            pass
        time.sleep(3 * (i + 1))
    return None


def wiki(client, titles: list[str], lang: str = "fr") -> dict[str, dict]:
    """titre demandé -> {title, extract, lat, lon, en}. Suit les redirections ; les articles absents ne sont pas renvoyés."""
    out: dict[str, dict] = {}
    for i in range(0, len(titles), 20):
        batch = titles[i:i + 20]
        d = _get(client, f"https://{lang}.wikipedia.org/w/api.php", {
            "action": "query", "format": "json", "formatversion": 2, "redirects": 1, "titles": "|".join(batch), "exintro": 1, "explaintext": 1,
            "exlimit": 20, "colimit": "max", "lllimit": "max", "lllang": "en" if lang == "fr" else "fr", "prop": "extracts|coordinates|langlinks|pageprops"})
        if not d:
            continue
        q = d["query"]
        alias = {x["from"]: x["to"] for k in ("normalized", "redirects") for x in q.get(k, [])}
        pages = {p["title"]: p for p in q["pages"] if not p.get("missing")}
        for t in batch:
            cur = t
            for _ in range(3):
                cur = alias.get(cur, cur)
            p = pages.get(cur)
            if not p or not p.get("extract") or "disambiguation" in p.get("pageprops", {}):
                continue
            c = (p.get("coordinates") or [{}])[0]
            out[t] = {"title": p["title"], "extract": p["extract"], "lat": c.get("lat"), "lon": c.get("lon"),
                      "en": (p.get("langlinks") or [{}])[0].get("title"), "url": f"https://{lang}.wikipedia.org/wiki/" + p["title"].replace(" ", "_")}
    return out


def clean(text: str, limit: int = 330) -> str:
    """Premières phrases, sans les parenthèses de prononciation / écritures non latines."""
    t = re.sub(r"\s+", " ", text)
    for _ in range(3):
        t = re.sub(r"\s*[\(\[]([^()\[\]]*)[\)\]]", lambda m: "" if re.search(r"[^\x00-\u024F\u2010-\u2026]|arabe|berbère|amazigh|Arabic|Berber|prononc|\bAPI\b|^\s*[;,]?\s*$|en anglais|Tamazight", m.group(1)) else m.group(0), t)
    t = re.sub(r",{2,}", ",", re.sub(r"\s+([,.])", r"\1", t)).strip()
    out = ""
    for s in re.split(r"(?<=[.!?])\s+(?=[A-ZÀ-Ý«])", t):
        if out and len(out) + len(s) > limit:
            break
        out += (" " if out else "") + s
    return out if len(out) <= limit + 160 else out[:limit].rsplit(" ", 1)[0] + "…"


def _aliases(name: str, raw: str, *more) -> list[str]:
    vals = [name, *raw.split(";"), *more]
    return sorted({normalize(re.sub(r"\s*\(.*?\)", "", v)).strip() for v in vals if v and len(v.strip()) >= 3})


def _score(q: str, title: str) -> bool:
    a, b = (set(normalize(x).replace("-", " ").replace("'", " ").split()) - {"de", "la", "le", "du", "des", "d", "l", "et", "el", "al"} for x in (q, title))
    return bool(a) and a <= b


def build() -> dict:
    with httpx.Client(headers=UA, follow_redirects=True) as client:
        rows = {slug: [[x.strip() for x in ln.split("|")] for ln in txt.strip().splitlines()] for slug, txt in SITES.items()}
        titles = [r[0] for v in rows.values() for r in v] + [d.split("|")[0] for d in DISHES] + [e.split("|")[0] for e in EVENTS]
        found = wiki(client, list(dict.fromkeys(titles)))
        for t in [t for t in dict.fromkeys(titles) if t not in found]:             # autre titre : recherche Wikipédia, mots proches exigés
            d = _get(client, "https://fr.wikipedia.org/w/api.php", {"action": "query", "format": "json", "list": "search", "srsearch": t, "srlimit": 3})
            for h in (d or {}).get("query", {}).get("search", []):
                if _score(t, h["title"]):
                    got = wiki(client, [h["title"]]).get(h["title"])
                    if got and re.search(r"Maroc|maroc", got["extract"]) and not re.search(r"\b(club|football|gare|film|roman|footballeur|né en|né le|née le)\b", got["extract"][:300]):
                        found[t] = got
                        print(f"  ~ {t} -> {h['title']}")
                        break
            if t not in found:
                print(f"  ! sans article : {t}")
        en = wiki(client, [v["en"] for v in found.values() if v["en"]], "en")
        guide = {"generated": date.today().isoformat(), "cities": {}, "dishes": [], "events": [], "country": {}, "roads": {}}
        for slug, c in CITIES.items():
            sites = []
            for title, cat, mins, name, al in rows[slug]:
                w = found.get(title)
                e = en.get(w["en"]) if w and w["en"] else None
                lat, lon = (w["lat"], w["lon"]) if w else (None, None)
                if lat is None and (w or name in MANUAL):
                    lat, lon = geocode(client, name, slug)
                manual = MANUAL.get(name)
                sites.append({"name": name, "category": cat, "minutes": int(mins), "aliases": _aliases(name, al, title, w and w["en"]),
                              "description": manual or (clean(w["extract"]) if w else None), "description_en": clean(e["extract"]) if e else None,
                              "lat": lat, "lon": lon, "url": None if manual else w and w["url"],
                              "source": "Guide Trip Planner" if manual else "Wikipédia" if w else None})
            guide["cities"][slug] = {**c, "sites": sites}
        for d in DISHES:
            title, name, al, cities = d.split("|")
            w = found.get(title)
            if w or name in MANUAL:
                guide["dishes"].append({"name": name, "aliases": _aliases(name, al), "cities": [x for x in cities.split(";") if x],
                                        "description": MANUAL.get(name) or clean(w["extract"]), "url": w and w["url"]})
        for ev in EVENTS:
            title, name, when, city, al = ev.split("|")
            w = found.get(title)
            if w or name in MANUAL:
                guide["events"].append({"name": name, "when": when, "city": city, "aliases": _aliases(name, al),
                                        "description": MANUAL.get(name) or clean(w["extract"]), "url": w and w["url"]})
        guide["country"] = {k: {"keywords": kw.split(";"), "text": txt} for k, (kw, txt) in COUNTRY.items()}
        guide["roads"] = roads(client)
    return guide


def geocode(client, name: str, slug: str) -> tuple[float | None, float | None]:
    """Coordonnées d'un site via Nominatim (OpenStreetMap), limitées aux environs de la ville. Rien si aucun nom proche."""
    from .build import haversine
    from .enrich import latin
    c = _centers().get(slug)
    if not c:
        return None, None
    if name in MAP_POINTS:
        return MAP_POINTS[name]
    for i, q in enumerate([re.sub(r"\s*\(.*?\)", "", name), *MAP_NAMES.get(name, [])]):
        d = _get(client, "https://nominatim.openstreetmap.org/search", {
            "q": q, "format": "json", "limit": 5, "countrycodes": "ma", "accept-language": "fr", "bounded": 1,
            "viewbox": f"{c[1] - .5:.2f},{c[0] + .45:.2f},{c[1] + .5:.2f},{c[0] - .45:.2f}"})
        near = sorted((haversine(c[0], c[1], float(h["lat"]), float(h["lon"])), n, h) for n, h in enumerate(d or []))   # le plus proche du centre d'abord
        for km, _, h in near:
            label = latin(h.get("display_name", "").split(",")[0])
            limit = 6 if re.search(r"m[ée]dina|kasbah|souk|plage$", q, re.I) and i else 45        # nom générique : uniquement en ville
            same = fuzz.token_sort_ratio(normalize(q), normalize(label)) >= 72 or (not i and fuzz.token_set_ratio(normalize(q), normalize(label)) >= 80)
            if km <= limit and h.get("class") not in ("shop", "office") and same:
                print(f"  @ {name} -> {h['display_name'][:60]} [{h.get('class')}/{h.get('type')}, {km:.0f} km]")
                return float(h["lat"]), float(h["lon"])
    print(f"  - sans coordonnées : {name}")
    return None, None


@lru_cache(maxsize=1)
def _centers() -> dict[str, tuple[float, float]]:
    from .build import load, parse_wikidata
    out = {}
    for c in json.loads((ROOT / "data_pipeline" / "cities.json").read_text("utf8")):
        raw = load(c["name"], "wikidata") if c["cc"] == "MA" else None
        if raw and "-1" not in raw["entities"]:
            w = parse_wikidata(raw)
            out[slugify(c["name"])] = (w["lat"], w["lon"])
    return out


def roads(client) -> dict:
    """Distances et durées routières entre les villes du jeu de données (serveur public OSRM)."""
    cities = [{"slug": k, "latitude": v[0], "longitude": v[1]} for k, v in _centers().items()]
    pts = ";".join(f"{c['longitude']:.5f},{c['latitude']:.5f}" for c in cities)
    d = _get(client, f"https://router.project-osrm.org/table/v1/driving/{pts}", {"annotations": "duration,distance"})
    if not d or d.get("code") != "Ok":
        print("  ! OSRM indisponible : distances absentes")
        return {}
    out = {}
    for i, a in enumerate(cities):
        for j, b in enumerate(cities):
            if i < j and d["distances"][i][j]:
                out[f"{a['slug']}|{b['slug']}"] = [round(d["distances"][i][j] / 1000), round(d["durations"][i][j] / 60)]
    return out


if __name__ == "__main__":
    g = build()
    OUT.write_text(json.dumps(g, ensure_ascii=False, indent=1), "utf8")
    n = [s for c in g["cities"].values() for s in c["sites"]]
    print(f"[guide] {len(g['cities'])} villes, {len(n)} sites ({sum(1 for s in n if s['description'])} documentés), {len(g['dishes'])} plats, {len(g['events'])} festivals, {len(g['roads'])} trajets")
