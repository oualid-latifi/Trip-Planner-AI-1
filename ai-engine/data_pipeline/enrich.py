"""Étape 4 bis — ENRICHISSEMENT. Fusionne data/guide.json (Wikipédia + conseils de l'équipe) dans les villes construites par build.py.

Un site déjà présent dans OpenStreetMap garde ses horaires et reçoit son nom français et sa description ; sinon il est ajouté avec les
coordonnées de Wikipédia. Les sites à plus de 45 km ne vont pas dans les programmes : ils restent des idées d'excursion.
"""
from __future__ import annotations

import json
import re

from rapidfuzz import fuzz

from app.nlu.embeddings import normalize
from .collect import ROOT
from .reference import CATEGORY_DEFAULTS

GUIDE = ROOT / "data" / "guide.json"
FOOD_LODGING = {"restaurant", "cafe", "hotel"}
TEAM = "Guide Trip Planner"


def latin(name: str) -> str:
    """« Dar Bellarj دار بلارج » -> « Dar Bellarj » (inchangé si le nom n'a pas de partie latine)."""
    t = re.sub(r"[^\x00-\u024F\u2010-\u2027]+", " ", name)
    t = re.sub(r"\s+", " ", t).strip(" -–/()")
    return t if len(re.sub(r"[^A-Za-zÀ-ÿ]", "", t)) >= 3 else name


def _same(p: dict, site: dict, dist: float | None) -> bool:
    n = normalize(p["name"])
    best = max((fuzz.ratio(n, a) for a in site["aliases"]), default=0)
    if best >= 88:
        return dist is None or dist < (30 if best >= 97 and p["category"] not in ("beach",) else 2)     # nom identique : même site (dunes, parcs étendus)
    if dist is not None and dist < 0.04 and p["category"] == site["category"] == "museum":
        return True                                                                        # même bâtiment sous un autre nom
    return dist is not None and dist < 0.12 and max((fuzz.token_set_ratio(n, a) for a in site["aliases"]), default=0) >= 75


FREE = re.compile(r"^(?:Place|Médina|Ancienne médina|Mellah|Grand Socco|Petit Socco|Port|Marina|Quartier|Kasbah de Tanger|Kasbah des Oudayas|Bab|Portes?|Remparts|Skala de la|Village|Souk|Colline|Diabat|Lion|"
                  r"Source|Ras El Ma|Azrou|Azemmour|Taghazout|Moulay|Parc de la Ligue|Vallée|Rissani|Dunes|Oasis|Cap|Lac|Lagune|Vue|Figuig|Saïdia|Agdz|M'|Jardin Jnan)")      # accès libre


def enrich(cities: list[dict], today: str) -> None:
    if not GUIDE.exists():
        print("[enrich] data/guide.json absent : étape ignorée")
        return
    from .build import haversine
    guide = json.loads(GUIDE.read_text("utf8"))
    for c in cities:
        for p in c["places"]:
            p["name"] = latin(p["name"])
        g = guide["cities"].get(c["slug"])
        if not g:
            continue
        for k in ("budget_low", "budget_medium", "budget_high"):
            c[k] = round(c[k] * g.get("cost", 1.0))
        meta = {"updated_at": today, "is_estimate": False}
        claimed: set[int] = set()                                                  # lieux déjà rattachés à un site du guide
        for i, s in enumerate(g["sites"]):
            d = haversine(c["latitude"], c["longitude"], s["lat"], s["lon"]) if s["lat"] is not None else None
            same = [p for p in c["places"] if id(p) not in claimed and p["category"] not in FOOD_LODGING and s["category"] != "cafe"
                    and _same(p, s, haversine(p["latitude"], p["longitude"], s["lat"], s["lon"]) if d is not None else None)]
            minutes, price, indoor, app = CATEGORY_DEFAULTS[s["category"]]
            if s["category"] in ("beach", "viewpoint", "market") or FREE.search(s["name"]):
                price = 0
            base = {"name": s["name"], "price_level": price, "category": s["category"], "app_category": app, "visit_minutes": s["minutes"], "popularity": round(1.0 - 0.02 * i, 2)}
            if s["description"]:
                base |= {"description": s["description"], "source": s["source"], "source_url": s["url"]}
            if same:
                keep = max(same, key=lambda p: (bool(p["opening_hours"]), p["popularity"]))
                keep.update(base)
                claimed.add(id(keep))
                c["places"] = [p for p in c["places"] if p is keep or p not in same]
            elif d is not None and d <= 45 and s["description"]:
                c["places"].append({"osm_id": f"guide-{c['slug']}-{i}", "latitude": round(s["lat"], 6), "longitude": round(s["lon"], 6),
                                    "opening_hours": None, "indoor": indoor, "tags": [s["category"]],
                                    "visit_minutes_estimate": True, "price_estimate": True, **base, **meta})
                claimed.add(id(c["places"][-1]))
            if s["description"]:
                c["chunks"].append({"topic": "attractions", "text": f"{s['name']} — {s['description']}", "source": s["source"], "source_url": s["url"], **meta})
        for topic, text in (("overview", g["summary"]), ("accommodation", "Où dormir : " + " ; ".join(g["areas"])), ("practical", " ".join(g["tips"])),
                            ("shopping", "Shopping : " + " ; ".join(g["shopping"])), ("food", "Spécialités : " + " ; ".join(g["food"])),
                            ("activities", "En famille : " + " ; ".join(g["family"]) + ". Excursions : " + " ; ".join(g["trips"]) + ". Le soir : " + g["night"])):
            c["chunks"].append({"topic": topic, "text": f"{c['name']}. {text}", "source": TEAM, "source_url": None, **meta})
        c["description"] = c["description"] or g["summary"]
