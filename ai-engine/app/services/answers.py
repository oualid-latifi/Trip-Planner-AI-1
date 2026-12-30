"""Réponses détaillées en français, composées à partir du guide et de la base. Une donnée absente n'est pas affichée, jamais inventée.

Chaque fonction renvoie (texte, sources). Les listes utilisent « • » et des retours à la ligne : l'application les affiche telles quelles.
"""
from __future__ import annotations

import re
from datetime import date

from sqlalchemy.orm import Session

from ..config import settings
from ..db import City
from ..nlu.embeddings import normalize
from ..schemas import SourceOut
from . import catalog, guide
from .i18n import MONTH_NAMES

MONTHS = MONTH_NAMES["fr"]
TEAM = SourceOut(source="Guide Trip Planner", url=None)
OSM = SourceOut(source="OpenStreetMap", url="https://www.openstreetmap.org/")
CAT = {"museum": "musée", "gallery": "galerie", "historic": "monument", "attraction": "lieu à voir", "viewpoint": "point de vue", "park": "nature", "garden": "jardin",
       "beach": "plage", "zoo": "zoo", "theme_park": "parc de loisirs", "aquarium": "aquarium", "market": "marché / souk", "cafe": "café", "restaurant": "restaurant", "hotel": "hôtel"}
CUISINE = {"moroccan": "marocain", "italian": "italien", "french": "français", "seafood": "fruits de mer", "fish": "poisson", "regional": "cuisine locale", "local": "cuisine locale",
           "international": "international", "mediterranean": "méditerranéen", "asian": "asiatique", "american": "américain", "spanish": "espagnol", "japanese": "japonais",
           "coffee_shop": "café", "steak_house": "grillades", "grill": "grillades", "barbecue": "grillades", "breakfast": "petit-déjeuner", "vegetarian": "végétarien", "arab": "oriental",
           "sandwich": "sandwichs", "burger": "burgers", "chicken": "poulet", "indian": "indien", "chinese": "chinois", "thai": "thaï", "lebanese": "libanais", "ice_cream": "glaces",
           "tapas": "tapas", "cake": "pâtisseries", "crepe": "crêpes", "juice": "jus", "pizza": "pizza", "african": "africain", "italian_pizza": "pizza", "moroccan_dishes": "marocain", "sushi": "sushi", "kebab": "kebab",
           "couscous": "couscous", "pasta": "pâtes", "european": "européen", "oriental": "oriental", "mexican": "mexicain", "pastry": "pâtisseries", "tea": "thé", "vegan": "vegan",
           "turkish": "turc", "korean": "coréen", "portuguese": "portugais", "greek": "grec", "berber": "amazigh", "syrian": "syrien", "tajine": "tajine", "panini": "paninis"}
FOOD_WISH = {"pizza": {"pizza", "italian"}, "italien": {"italian", "pizza"}, "sushi": {"sushi", "japanese"}, "japonais": {"japanese", "sushi"}, "poisson": {"fish", "seafood"},
             "fruits de mer": {"seafood", "fish"}, "burger": {"burger", "american"}, "vegetarien": {"vegetarian", "vegan"}, "vegan": {"vegan", "vegetarian"}, "asiatique": {"asian", "chinese", "thai", "japanese"},
             "marocain": {"moroccan", "regional", "local"}, "francais": {"french"}, "grillade": {"grill", "barbecue", "steak_house"}, "indien": {"indian"}, "cafe": {"coffee_shop"}}
SITE_WISH = [(r"musee|museum|expo|pluie|pleut|interieur", {"museum", "gallery"}), (r"jardin|parc\b|nature|garden|vert", {"garden", "park", "viewpoint"}), (r"monument|histoire|historique|patrimoine", {"historic"}),
             (r"plage|mer\b|beach", {"beach"}), (r"vue|panorama|photo|coucher", {"viewpoint", "historic"}), (r"souk|marche", {"market"})]
FOOD_LODGING = {"restaurant", "cafe", "hotel"}
DAYS = {"Mo": "lun", "Tu": "mar", "We": "mer", "Th": "jeu", "Fr": "ven", "Sa": "sam", "Su": "dim", "PH": "jours fériés", "off": "fermé", "closed": "fermé", "Jan": "janv.", "Feb": "févr.", "Mar": "mars", "Apr": "avril", "May": "mai",
        "Jun": "juin", "Jul": "juil.", "Aug": "août", "Sep": "sept.", "Oct": "oct.", "Nov": "nov.", "Dec": "déc."}


def bullets(items) -> str:
    return "\n".join(f"• {x}" for x in items if x)


def de(name: str) -> str:
    """« de Fès », « d'Agadir »."""
    return f"d'{name}" if normalize(name)[0] in "aeiou" else f"de {name}"


def cap(t: str) -> str:
    return t[:1].upper() + t[1:] if t else t


def duration(m: int) -> str:
    if m < 60:
        return f"{m} min"
    return f"{m // 60} h" + (f" {m % 60:02d}" if m % 60 else "")


def dh(eur: float) -> int:
    v = eur * settings.eur_rates["MAD"]
    return int(round(v / 10) * 10)


def hours_fr(h: str | None) -> str | None:
    """« Mo-Su 09:00-18:00 » -> « lun-dim 09:00-18:00 » ; horaires trop complexes : non affichés."""
    if not h or len(h) > 90:
        return None
    return re.sub(r"\b(Mo|Tu|We|Th|Fr|Sa|Su|PH|off|closed|Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\b", lambda m: DAYS[m.group(1)], h).replace('"', "")


def months_fr(lst: list[int]) -> str:
    """[3,4,5,10] -> « mars à mai, octobre »."""
    out, i = [], 0
    lst = sorted(lst or [])
    while i < len(lst):
        j = i
        while j + 1 < len(lst) and lst[j + 1] == lst[j] + 1:
            j += 1
        out.append(MONTHS[lst[i] - 1] if i == j else f"{MONTHS[lst[i] - 1]}{' et ' if j == i + 1 else ' à '}{MONTHS[lst[j] - 1]}")
        i = j + 1
    return ", ".join(out)


# ----------------------------------------------------------------------------- lieux

def sites(s: Session, city: City) -> list[dict]:
    """Sites du guide (dans l'ordre d'intérêt) puis autres lieux d'OpenStreetMap, sans doublon."""
    g = guide.city(city.slug)
    places = {p.name: p for p in catalog.city_places(s, city.id)}
    out, seen = [], set()
    for x in (g or {}).get("sites", []):
        p = places.get(x["name"])
        out.append({**x, "hours": p.opening_hours if p else None})
        seen.add(x["name"])
    for p in places.values():
        if p.name not in seen and p.category not in FOOD_LODGING and p.category != "market":
            real = p.description and not re.match(r"^\w[\w ]{2,14} à ", p.description)
            out.append({"name": p.name, "category": p.category, "minutes": p.visit_minutes, "description": p.description if real else None, "lat": p.latitude, "lon": p.longitude,
                        "hours": p.opening_hours, "url": p.source_url, "source": p.source})
    return out


def _site_line(x: dict) -> str:
    kind = CAT.get(x["category"], "lieu")
    d = guide.short(x.get("description"))
    return f"{x['name']} ({kind}, environ {duration(x['minutes'] or 60)})" + (f" : {d}" if d else "")


def attractions(s, city, msg, *, offset=0, n=6) -> tuple[str, list, int]:
    all_sites = sites(s, city)
    wish = next((cats for rx, cats in SITE_WISH if re.search(rx, normalize(msg))), None)
    chosen = [x for x in all_sites if x["category"] in wish] if wish else all_sites
    chosen = chosen or all_sites
    page = chosen[offset:offset + n]
    if not page:
        return f"Je vous ai montré tous les lieux que je connais à {city.name}.", [OSM], 0
    head = f"D'autres lieux à {city.name} :" if offset else f"À voir à {city.name} :"
    rest = len(chosen) - offset - len(page)
    txt = head + "\n" + bullets(_site_line(x) for x in page)
    if rest > 0:
        txt += f"\n\nJ'ai encore {rest} autre{'s' if rest > 1 else ''} lieu{'x' if rest > 1 else ''} : dites « encore »."
    src = [SourceOut(source=x["source"], url=x["url"]) for x in page if x.get("url")][:2] or [OSM]
    return txt, src, offset + len(page) if rest > 0 else 0


def beach(s, city) -> tuple[str, list]:
    b = [x for x in sites(s, city) if x["category"] == "beach"]
    if not b:
        near = sorted((r[1], slug) for slug in guide.data()["cities"] if slug != city.slug and any(x["category"] == "beach" for x in guide.city(slug)["sites"][:6])
                      and (r := guide.road(city.slug, slug)))
        opts = [f"{_name(s, sl)}, à environ {duration(m)} de route" for m, sl in near[:3]]
        return f"{city.name} n'a pas de plage dans ma base." + ("\n\nLes plages les plus proches :\n" + bullets(opts) if opts else ""), [TEAM]
    rows = catalog.city_climate(s, city.id)
    warm = [r.month for r in rows if r.temp_max_c and r.temp_max_c >= 24]
    txt = f"Plages à {city.name} et autour :\n" + bullets(_site_line(x) for x in b[:6])
    if warm:
        txt += f"\n\nMois les plus agréables pour la plage, d'après le climat : {months_fr(warm)}."
    return txt + "\nBaignez-vous de préférence sur les plages surveillées : l'Atlantique peut avoir de forts courants.", [SourceOut(source=x["source"], url=x["url"]) for x in b[:1] if x.get("url")] or [OSM]


def _name(s, slug: str) -> str:
    c = s.query(City).filter_by(slug=slug).one_or_none()
    return c.name if c else slug


def place_info(s, city: City | None, x: dict) -> tuple[str, list]:
    p = next((p for p in catalog.city_places(s, city.id) if p.name == x["name"]), None) if city else None
    txt = f"{x['name']}" + (f" ({city.name})" if city and normalize(city.name) not in normalize(x["name"]) else "")
    txt += "\n\n" + (x.get("description") or f"{cap(CAT.get(x['category'], 'lieu'))}. Je n'ai pas de description détaillée de ce lieu.")
    facts = [f"Type : {CAT.get(x['category'], 'lieu')}", f"Durée conseillée : environ {duration(x['minutes'])} (estimation)" if x.get("minutes") else None]
    if city and x.get("lat") is not None:
        from .itinerary import dist_km
        d = dist_km((city.latitude, city.longitude), (x["lat"], x["lon"]))
        facts.append("Situation : dans le centre ou tout près" if d < 1.5 else f"Situation : à environ {d:.0f} km du centre {de(city.name)}, à vol d'oiseau")
    h = hours_fr(p.opening_hours) if p else None
    facts.append(f"Horaires (OpenStreetMap) : {h}" if h else "Horaires et tarif : je ne les ai pas de façon fiable, vérifiez avant d'y aller" if x["category"] in ("museum", "zoo", "historic", "garden") else None)
    txt += "\n\n" + bullets(facts)
    if city and x.get("lat") is not None:
        near = sorted((dist_km((x["lat"], x["lon"]), (o["lat"], o["lon"])), o["name"]) for o in sites(s, city) if o["name"] != x["name"] and o.get("lat") is not None and o.get("description"))
        near = [f"{n} ({'à deux pas' if d < 0.4 else f'{d:.1f} km'.replace('.', ',')})" for d, n in near[:3] if d < 4]
        if near:
            txt += "\n\nÀ combiner avec : " + ", ".join(near) + "."
    return txt, [SourceOut(source=x.get("source") or "OpenStreetMap", url=x.get("url"))]


# ----------------------------------------------------------------------------- ville

def city_info(s, city) -> tuple[str, list]:
    g = guide.city(city.slug)
    top = [x["name"] for x in sites(s, city)[:5]]
    if not g:
        return f"{city.name}. {city.description or ''}\n\nÀ voir :\n{bullets(top)}", [SourceOut(source=city.source, url=city.source_url)]
    txt = f"{city.name} : {g['hook']}\n\n{g['summary']}\n\nÀ ne pas manquer :\n{bullets(top)}\n\nEn bref :\n"
    txt += bullets([f"Région : {g['region']}", f"Idéal pour : {g['ideal']}", f"Durée conseillée : {g['days']}",
                    f"Meilleurs mois : {months_fr(city.best_months)} (d'après le climat)" if city.best_months else None,
                    f"À goûter : {g['food'][0]}", f"Budget moyen : environ {dh(city.budget_medium)} DH par jour et par personne (estimation)"])
    return txt, [TEAM, SourceOut(source="Wikivoyage", url=city.source_url)]


def food(s, city, msg, *, offset=0, near: dict | None = None, brief=False) -> tuple[str, list, int]:
    g = guide.city(city.slug)
    n = normalize(msg)
    wish = next(((w, tags) for w, tags in FOOD_WISH.items() if re.search(rf"\b{w}", n)), None)
    if wish and wish[0] == "cafe" and re.search(r"restaurant|manger", n):
        wish = None
    seen, rows = set(), []
    for p in catalog.city_places(s, city.id, categories={"restaurant", "cafe"}):
        tags = {t.strip() for x in (p.tags or []) for t in x.split(";")}
        if p.name in seen or re.search(r"tours?\b|bazaar|travel", normalize(p.name)) or (wish and not tags & wish[1] and not (wish[0] == "cafe" and p.category == "cafe")):
            continue
        seen.add(p.name)
        rows.append((p, tags))
    if near and near.get("lat") is not None:
        from .itinerary import dist_km
        rows.sort(key=lambda r: dist_km((near["lat"], near["lon"]), (r[0].latitude, r[0].longitude)))
    parts = []
    if g and not offset and not wish and not near:
        parts.append(f"Spécialités à goûter à {city.name} :\n" + bullets(cap(x) for x in (g["food"][:3])))
    k = 4 if brief else 6
    page = rows[offset:offset + k]
    if page:
        def line(p, tags):
            cu = [CUISINE[t] for t in sorted(x.lower().replace(" ", "_") for x in tags) if t in CUISINE]
            h = hours_fr(p.opening_hours)
            return p.name + (f" : {', '.join(dict.fromkeys(cu[:3]))}" if cu else "") + (f" (ouvert {h})" if h and len(h) < 30 else "")
        head = (f"Restaurants proches de {near['name']} :" if near else f"Adresses « {wish[0]} » à {city.name} :" if wish else f"D'autres adresses à {city.name} :" if offset else f"Quelques adresses à {city.name} :")
        parts.append(head + "\n" + bullets(line(p, t) for p, t in page))
    elif wish:
        parts.append(f"Je n'ai pas d'adresse « {wish[0]} » à {city.name} dans ma base.")
    elif offset:
        parts.append(f"Je vous ai donné toutes mes adresses à {city.name}.")
    if not offset and not brief:
        parts.append("Bon à savoir : je n'ai ni les avis ni les prix actuels de ces restaurants. Regardez la carte avant de vous asseoir.")
    more = offset + k < len(rows)
    return "\n\n".join(parts), [OSM, TEAM], offset + k if more else 0


def accommodation(s, city, *, offset=0, near=None, brief=False) -> tuple[str, list, int]:
    g = guide.city(city.slug)
    parts = []
    if g and not offset:
        parts.append(f"Où dormir à {city.name}, selon le quartier :\n" + bullets(g["areas"]))
    rows = [p for p in catalog.city_places(s, city.id, categories={"hotel"})]
    if near and near.get("lat") is not None:
        from .itinerary import dist_km
        rows.sort(key=lambda p: dist_km((near["lat"], near["lon"]), (p.latitude, p.longitude)))
    k = 4 if brief else 6
    page = rows[offset:offset + k]
    if page:
        parts.append((f"Hébergements proches de {near['name']} :" if near else f"D'autres hébergements à {city.name} :" if offset else f"Quelques hébergements à {city.name} :") + "\n" + bullets(p.name for p in page))
    if not brief and not offset:
        parts.append(f"Budget logement : comptez environ {dh(city.budget_low * .45)} DH par nuit et par personne en économique, {dh(city.budget_medium * .45)} DH en milieu de gamme (estimation). "
                     "Je ne connais pas les disponibilités : comparez les prix avant de réserver.")
    return "\n\n".join(parts) or f"Je n'ai pas d'hébergement à {city.name} dans ma base.", [TEAM, OSM], offset + k if offset + k < len(rows) else 0


def shopping(s, city) -> tuple[str, list]:
    g = guide.city(city.slug)
    if not g:
        return f"Je n'ai pas de données shopping pour {city.name}.", []
    return (f"Shopping à {city.name} :\n{bullets(cap(x) for x in g['shopping'])}\n\nPour bien négocier :\n"
            + bullets(["Proposez calmement un prix plus bas, avec le sourire.", "Comparez deux ou trois boutiques avant d'acheter.", "Dans les ensembles artisanaux, les prix sont affichés."])), [TEAM]


def shopping_all(s, msg: str) -> tuple[str, list]:
    """Achats sans ville précise : villes dont les spécialités contiennent le produit demandé."""
    skip = {"acheter", "maroc", "quoi", "shopping", "souvenirs", "souvenir", "faire", "veux", "trouver", "marocain", "cadeau", "cadeaux", "ramener", "pour", "dans", "bien"}
    words = [w[:5] for w in re.findall(r"[a-z]{4,}", normalize(msg)) if w not in skip]
    hits = [(sl, x) for sl, c in guide.data()["cities"].items() for x in c["shopping"] if any(w in normalize(x) for w in words)]
    if hits:
        return "Voici où chercher :\n" + bullets(f"{_name(s, sl)} : {x}" for sl, x in hits[:7]) + "\n\nComparez deux ou trois boutiques et négociez calmement.", [TEAM]
    main = [(sl, guide.city(sl)["shopping"][0]) for sl in ("marrakech", "fes", "safi", "essaouira", "meknes", "taroudant") if guide.city(sl)]
    return "Les achats typiques, ville par ville :\n" + bullets(f"{_name(s, sl)} : {x}" for sl, x in main) + "\n\nDites-moi un produit ou une ville pour plus de détails.", [TEAM]


def family(s, city) -> tuple[str, list]:
    g = guide.city(city.slug)
    kid = [x for x in sites(s, city) if x["category"] in ("zoo", "park", "garden", "beach", "aquarium", "theme_park") and x.get("description")][:3]
    txt = f"{city.name} en famille :\n" + bullets(cap(x) for x in (g["family"] if g else []))
    if kid:
        txt += "\n\nLieux adaptés aux enfants :\n" + bullets(_site_line(x) for x in kid)
    return txt + "\n\nMon conseil : prévoyez deux visites par jour au maximum, avec une pause à l'ombre l'après-midi.", [TEAM]


def nightlife(s, city) -> tuple[str, list]:
    g = guide.city(city.slug)
    ev = guide.events_of(city.slug)
    txt = f"Le soir à {city.name} : {g['night']}" if g else f"Je n'ai pas d'information sur les soirées à {city.name}."
    if ev:
        txt += "\n\nÀ surveiller aussi :\n" + bullets(f"{e['name']} ({e['when']})" for e in ev)
    return txt + "\n\nPour rentrer tard, préférez un taxi et les rues animées.", [TEAM]


def trips(s, city) -> tuple[str, list]:
    g = guide.city(city.slug)
    txt = f"Excursions depuis {city.name} :\n" + bullets(cap(x) for x in (g["trips"] if g else []))
    near = sorted((r[1], r[0], sl) for sl in guide.data()["cities"] if sl != city.slug and (r := guide.road(city.slug, sl)))[:4]
    if near:
        txt += "\n\nVilles proches, par la route :\n" + bullets(f"{_name(s, sl)} : {km} km, environ {duration(round(m / 5) * 5)}" for m, km, sl in near)
    return txt, [TEAM, SourceOut(source="OSRM / OpenStreetMap", url="https://project-osrm.org/")]


def practical(s, city) -> tuple[str, list]:
    g = guide.city(city.slug)
    return f"Mes conseils pour {city.name} :\n" + bullets(g["tips"] if g else []), [TEAM]


def safety(s, city) -> tuple[str, list]:
    g = guide.city(city.slug)
    txt = guide.data()["country"].get("securite", {}).get("text", "")
    if city and g:
        txt = f"{city.name} se visite sans difficulté particulière avec les précautions habituelles.\n\n{txt}\n\nÀ {city.name} en particulier :\n" + bullets(g["tips"][:3])
    return txt, [TEAM]


def culture(s, city, msg) -> tuple[str, list]:
    key = guide.country_topic(msg)
    if key in ("tenue", "ramadan", "argent", "langues", "traditions", "negocier"):
        return guide.data()["country"][key]["text"], [TEAM]
    g, ev = guide.city(city.slug), guide.events_of(city.slug)
    parts = [f"Culture et ambiance à {city.name} : {g['hook']}." if g else f"Culture à {city.name}."]
    if ev:
        parts.append("Grands rendez-vous :\n" + bullets(f"{e['name']} ({e['when']}) : {guide.short(e['description'])}" for e in ev) + "\nLes dates changent chaque année : vérifiez le programme officiel.")
    cult = [x for x in sites(s, city) if x["category"] in ("historic", "museum") and x.get("description")][:4]
    if cult:
        parts.append("Lieux de culture :\n" + bullets(_site_line(x) for x in cult))
    if g:
        parts.append("Artisanat : " + " ; ".join(g["shopping"][:2]) + ".")
    return "\n\n".join(parts), [TEAM]


# ----------------------------------------------------------------------------- transport, météo, budget

def transport(s, city, msg="") -> tuple[str, list]:
    rows = catalog.city_transport(s, city.id)
    label = {"airport": "Aéroport", "train_station": "Gare", "bus_station": "Gare routière"}
    seen, items = set(), []
    for r in rows:
        key = (r.mode, normalize(r.name).split(" ")[0])
        if re.search(r"taxi", normalize(r.name)) or key in seen or sum(1 for m, _ in seen if m == r.mode) >= 2 or (r.mode == "train_station" and city.slug not in guide.RAIL):
            continue
        seen.add(key)
        name = re.sub(r"[^\x00-\u024F\u2010-\u2027]+", "", r.name).strip(" -/") or r.name
        kind = "" if normalize(name).startswith(normalize(label[r.mode]).split()[0]) else label[r.mode] + " "
        items.append(f"{kind}{name} : {r.details.replace('à environ 0 km du centre', 'en plein centre')}")
    parts = [f"Venir à {city.name} et s'y déplacer"]
    if items:
        parts.append("Points d'arrivée :\n" + bullets(items))
    if city.slug in guide.HIGH_SPEED:
        parts.append("Train : la ville est desservie par l'ONCF, y compris par la ligne à grande vitesse Al Boraq.")
    elif city.slug in guide.RAIL:
        parts.append("Train : la ville est desservie par l'ONCF.")
    else:
        parts.append("Train : pas de liaison ferroviaire voyageurs que je connaisse ; on vient en autocar (CTM, Supratours), en grand taxi ou en voiture.")
    near = sorted((r[1], r[0], sl) for sl in ("casablanca", "marrakech", "fes", "tanger", "agadir") if sl != city.slug and (r := guide.road(city.slug, sl)))[:3]
    if near:
        parts.append("Par la route :\n" + bullets(f"depuis {_name(s, sl)} : {km} km, environ {duration(round(m / 5) * 5)}" for m, km, sl in near))
    if re.search(r"aeroport|airport", normalize(msg)):
        parts.append("De l'aéroport au centre : le taxi est le plus simple ; demandez le tarif affiché ou fixez le prix avant de monter. Une navette ou un bus existe dans certaines villes : renseignez-vous à l'arrivée.")
    else:
        parts.append("Sur place : la médina se visite à pied ; pour le reste, prenez un petit taxi en demandant le compteur.")
    return "\n\n".join(parts), [OSM, TEAM]


def route(s, a: City, b: City) -> tuple[str, list]:
    r = guide.road(a.slug, b.slug)
    parts = [f"{cap(de(a.name))} à {b.name}"]
    items = []
    if r:
        items.append(f"Voiture ou grand taxi : {r[0]} km, environ {duration(round(r[1] / 5) * 5)} sans les pauses")
    if {a.slug, b.slug} <= guide.HIGH_SPEED:
        items.append("Train : oui, avec la ligne à grande vitesse Al Boraq, le plus rapide")
    elif {a.slug, b.slug} <= guide.RAIL:
        items.append("Train (ONCF) : possible, parfois avec un changement")
    else:
        items.append("Train : pas de liaison directe jusqu'à " + (b.name if b.slug not in guide.RAIL else a.name))
    items.append("Autocar (CTM, Supratours) : à vérifier, les départs sont quotidiens sur la plupart des grands axes")
    parts.append(bullets(items))
    if r and r[1] >= 330:
        parts.append("Le trajet est long : prévoyez une étape ou une journée entière.")
    elif r and r[1] <= 100:
        parts.append("C'est assez proche pour une excursion à la journée.")
    parts.append("Durées calculées sur la carte, hors circulation. Vérifiez horaires et prix auprès des compagnies.")
    return "\n\n".join(parts), [SourceOut(source="OSRM / OpenStreetMap", url="https://project-osrm.org/"), TEAM]


def _feel(tmax: float) -> tuple[str, str]:
    if tmax >= 36:
        return "très chaud", "sorties tôt le matin et le soir, chapeau, crème solaire et beaucoup d'eau"
    if tmax >= 30:
        return "chaud", "vêtements légers, chapeau et crème solaire ; pause à l'ombre l'après-midi"
    if tmax >= 24:
        return "agréable", "tenue légère et un gilet pour le soir"
    if tmax >= 18:
        return "doux", "vêtements de mi-saison et une veste"
    return "frais", "manteau ou veste chaude, surtout le soir"


def weather(s, city, month: int | None, msg="") -> tuple[str, list]:
    rows = {r.month: r for r in catalog.city_climate(s, city.id)}
    src = [SourceOut(source="Open-Meteo", url="https://open-meteo.com/")]
    if not rows:
        return f"Je n'ai pas de données météo pour {city.name}.", src
    now = re.search(r"aujourd|demain|maintenant|actuel|en ce moment|cette semaine|ce week|today|tomorrow|now\b", normalize(msg))
    note = ""
    if now and not month:
        month = date.today().month
        note = "\n\nJe n'ai pas la météo en direct : ce sont les moyennes habituelles du mois. Pour les prévisions, consultez une application météo."
    if month and month in rows:
        r = rows[month]
        feel, wear = _feel(r.temp_max_c)
        rain = "presque pas de pluie" if r.rainy_days < 1 else f"environ {round(r.rainy_days)} jour{'s' if round(r.rainy_days) > 1 else ''} de pluie"
        good = month in (city.best_months or [])
        txt = f"{city.name} en {MONTHS[month - 1]} : temps {feel}\n\n" + bullets([f"Moyenne : {round(r.temp_mean_c)} °C, maximum moyen : {round(r.temp_max_c)} °C", f"Pluie : {rain}", f"À prévoir : {wear}"])
        txt += "\n\nC'est l'un des meilleurs mois pour y aller." if good else f"\n\nMois encore plus agréables : {months_fr(city.best_months)}."
        if re.search(r"neige|ski", normalize(msg)):
            txt += ("\n\nNeige : possible en hiver, surtout de décembre à février, mais jamais garantie. Renseignez-vous juste avant de partir." if city.slug == "ifrane"
                    else "\n\nNeige : je n'ai pas de donnée sur la neige pour cette ville. Pour en voir, Ifrane est la destination habituelle en hiver.")
        return txt + note, src
    season = [("Hiver", (12, 1, 2)), ("Printemps", (3, 4, 5)), ("Été", (6, 7, 8)), ("Automne", (9, 10, 11))]
    lines = []
    for name, ms in season:
        rs = [rows[m] for m in ms if m in rows]
        if rs:
            tx, rd = sum(r.temp_max_c for r in rs) / len(rs), sum(r.rainy_days for r in rs) / len(rs)
            lines.append(f"{name} : {_feel(tx)[0]}, environ {round(tx)} °C l'après-midi, {'très peu de pluie' if rd < 1.5 else f'{round(rd)} jours de pluie par mois'}")
    return f"Climat à {city.name}\n\n{bullets(lines)}\n\nMeilleurs mois : {months_fr(city.best_months)}.\nDonnez-moi un mois pour plus de détails.", src


def budget(s, city, ctx: dict) -> tuple[str, list]:
    days, trav = ctx.get("days"), ctx.get("travelers") or 1
    low, med, high = city.budget_low, city.budget_medium, city.budget_high
    txt = f"Budget à {city.name}, par jour et par personne (estimations) :\n" + bullets(
        [f"Économique : environ {dh(low)} DH (auberge, street food, visites gratuites)", f"Milieu de gamme : environ {dh(med)} DH (riad simple ou hôtel, restaurants, visites)", f"Confort : environ {dh(high)} DH et plus"])
    txt += "\n\nRépartition d'un budget moyen :\n" + bullets([f"Logement : {dh(med * .45)} DH", f"Repas : {dh(med * .30)} DH", f"Visites et activités : {dh(med * .13)} DH", f"Transport sur place et divers : {dh(med * .12)} DH"])
    if days:
        who = f"{trav} personne{'s' if trav > 1 else ''}"
        txt += f"\n\nPour {days} jour{'s' if days > 1 else ''} et {who} : environ {dh(low * days * trav)} DH en économique, {dh(med * days * trav)} DH en milieu de gamme, sans le trajet pour venir."
        if ctx.get("budget_amount"):
            per = ctx["budget_amount"] / settings.eur_rates["MAD"] / (days * trav)
            v = ("confortable" if per >= med else "serré mais faisable en style économique" if per >= low * .9 else "trop juste : réduisez la durée ou choisissez une ville moins chère")
            txt += f"\nVotre budget de {round(ctx['budget_amount'])} DH est {v}."
    txt += "\n\nPour économiser : mangez dans les petits restaurants locaux, évitez les vacances scolaires et réservez tôt."
    return txt, [TEAM]


def compare(s, a: City, b: City) -> tuple[str, list]:
    ga, gb = guide.city(a.slug) or {}, guide.city(b.slug) or {}

    def bloc(c, g):
        rows = {r.month: r for r in catalog.city_climate(s, c.id)}
        sm = [rows[m].temp_max_c for m in (7, 8) if m in rows]
        return f"{c.name} : {g.get('hook', '')}\n" + bullets([
            "À voir : " + ", ".join(x["name"] for x in sites(s, c)[:3]), f"Idéal pour : {g.get('ideal')}" if g else None, f"Durée conseillée : {g.get('days')}" if g else None,
            f"Meilleurs mois : {months_fr(c.best_months)}" + (f" ; en été, environ {round(sum(sm) / len(sm))} °C l'après-midi" if sm else ""), f"Budget moyen : {dh(c.budget_medium)} DH par jour (estimation)"])
    r = guide.road(a.slug, b.slug)
    txt = f"{a.name} ou {b.name} ?\n\n{bloc(a, ga)}\n\n{bloc(b, gb)}\n\n"
    if ga and gb:
        txt += f"En résumé : choisissez {a.name} pour {ga['ideal']} ; choisissez {b.name} pour {gb['ideal']}."
    if r and r[1] <= 300:
        txt += f"\nVous pouvez aussi faire les deux : {r[0]} km les séparent, soit environ {duration(round(r[1] / 5) * 5)} de route."
    return txt, [TEAM, SourceOut(source="Open-Meteo", url="https://open-meteo.com/")]


def stay(s, city) -> tuple[str, list]:
    """« Combien de jours pour visiter X ? »"""
    g = guide.city(city.slug)
    top = [x["name"] for x in sites(s, city)]
    txt = f"Pour {city.name}, je conseille {g['days']}." if g else f"Pour {city.name}, comptez deux jours."
    txt += f"\n\nLe premier jour : {', '.join(top[:3])}." + (f"\nEnsuite : {', '.join(top[3:6])}." if len(top) > 3 else "")
    if g:
        txt += f"\n\nSi vous avez plus de temps, ajoutez une excursion :\n" + bullets(cap(x) for x in g["trips"][:3])
    return txt, [TEAM]


# ----------------------------------------------------------------------------- Maroc

CIRCUITS = [  # (nom, étapes avec nuits, à qui il convient)
    ("Mer et médina", [("marrakech", 3), ("essaouira", 2)], "un premier voyage tranquille"),
    ("Le Nord", [("tanger", 2), ("chefchaouen", 2)], "la fraîcheur, la mer et la montagne"),
    ("Capitale et Rif", [("rabat", 2), ("chefchaouen", 2), ("fes", 2)], "un voyage varié en une semaine"),
    ("Villes impériales", [("casablanca", 1), ("rabat", 1), ("meknes", 1), ("fes", 2), ("marrakech", 3)], "l'histoire et les monuments"),
    ("Grand Sud", [("marrakech", 2), ("ouarzazate", 1), ("merzouga", 2), ("fes", 2)], "le désert et les kasbahs"),
]


def circuits(s, days: int | None, n_cities: int | None) -> tuple[str, list]:
    """Circuits de plusieurs villes, avec les distances réelles entre les étapes."""
    ok = [c for c in CIRCUITS if (not days or sum(n for _, n in c[1]) <= days + 1) and (not n_cities or len(c[1]) == n_cities)]
    ok = ok or [c for c in CIRCUITS if not days or sum(n for _, n in c[1]) <= days + 1] or CIRCUITS[:2]
    blocs = []
    for name, steps, who in ok[-3:]:
        legs = [guide.road(a[0], b[0]) for a, b in zip(steps, steps[1:])]
        km = sum(r[0] for r in legs if r)
        blocs.append(f"{name}, pour {who} :\n" + bullets([" → ".join(f"{_name(s, sl)} ({n} nuit{'s' if n > 1 else ''})" for sl, n in steps),
                                                          f"Route : environ {km} km au total, étape la plus longue {duration(round(max(r[1] for r in legs if r) / 5) * 5)}"]))
    return ("Idées de circuits" + (f" pour {days} jours" if days else "") + " :\n\n" + "\n\n".join(blocs)
            + "\n\nMon conseil : dormez au moins deux nuits dans les grandes étapes. Dites-moi une ville et je prépare son programme jour par jour."), [TEAM, SourceOut(source="OSRM / OpenStreetMap", url="https://project-osrm.org/")]



def dish_info(d: dict, s) -> tuple[str, list]:
    where = [_name(s, x) for x in d["cities"]]
    return f"{d['name']}\n\n{d['description']}" + (f"\n\nOù la goûter : c'est une spécialité à {', '.join(where)}." if where else "\n\nVous en trouverez dans presque toutes les villes du Maroc."), [SourceOut(source="Wikipédia", url=d["url"]) if d["url"] else TEAM]


def dishes() -> tuple[str, list]:
    ds = guide.data()["dishes"]
    return "Les plats à goûter au Maroc :\n" + bullets(f"{d['name']} : {guide.short(d['description'], 130)}" for d in ds[:9]) + "\n\nDites-moi une ville et je vous donne ses spécialités et des adresses.", [SourceOut(source="Wikipédia", url="https://fr.wikipedia.org/wiki/Cuisine_marocaine")]


def event_info(e: dict, s) -> tuple[str, list]:
    return f"{e['name']} ({_name(s, e['city'])}, {e['when']})\n\n{e['description']}\n\nLes dates changent chaque année : vérifiez le programme officiel.", [SourceOut(source="Wikipédia", url=e["url"]) if e["url"] else TEAM]


def events(s) -> tuple[str, list]:
    return "Festivals et grands rendez-vous au Maroc :\n" + bullets(f"{e['name']} : {_name(s, e['city'])}, {e['when']}" for e in guide.data()["events"]) + "\n\nLes dates changent chaque année : vérifiez avant de réserver.", [TEAM]


def must_see(s) -> tuple[str, list]:
    order = ["marrakech", "fes", "chefchaouen", "merzouga", "ouarzazate", "essaouira", "casablanca", "meknes", "tanger"]
    return "Les incontournables du Maroc :\n" + bullets(f"{_name(s, o)} : {guide.city(o)['hook']}" for o in order if guide.city(o)) + "\n\nDites-moi combien de jours vous avez et ce que vous aimez : je vous aide à choisir.", [TEAM]


def overall_budget(s) -> tuple[str, list]:
    cs = sorted(s.query(City).all(), key=lambda c: (c.budget_medium, c.name))
    return (f"Au Maroc, comptez par jour et par personne environ {dh(cs[0].budget_low)} à {dh(cs[-1].budget_low)} DH en économique et {dh(cs[0].budget_medium)} à {dh(cs[-1].budget_medium)} DH en milieu de gamme (estimations).\n\n"
            + bullets([f"Villes plutôt abordables : {', '.join(c.name for c in cs[:4])}", f"Villes plus chères : {', '.join(c.name for c in cs[-3:])}"]) + "\n\nDonnez-moi une ville et un nombre de jours pour un calcul plus précis."), [TEAM]


def itinerary_summary(it: dict) -> str:
    out = []
    for d in it["days"][:7]:
        names = [a["name"] for a in d["activities"] if a["category"] != "FOOD"]
        out.append(f"Jour {d['dayNumber']} : " + (" → ".join(names) if names else "journée libre"))
    if len(it["days"]) > 7:
        out.append(f"… et {len(it['days']) - 7} autres jours dans le programme")
    return bullets(out)
