"""Routage intelligent (français + darija) : choisit la ou les fiches à donner, gère « encore », « oui », les lieux précis et les questions sur le Maroc.

answer() renvoie une ChatResponse, ou None pour laisser la main au classifieur et à la gestion classique de dialog.py.
"""
from __future__ import annotations

import re
from datetime import date

from sqlalchemy.orm import Session

from ..config import settings
from ..db import City
from ..nlu import entities as ent_mod
from ..nlu import rules
from ..nlu.embeddings import normalize
from . import answers as A
from . import guide, retrieval
from .dialog import Turn, _wrap

NEXT = {"attractions": "Que voir ?", "food": "Où manger ?", "accommodation": "Où dormir ?", "weather": "Quand partir ?", "budget": "Quel budget ?", "transport": "Comment y aller ?",
        "trips": "Quelles excursions ?", "shopping": "Où faire du shopping ?", "practical": "Tes conseils ?"}
INTENT_OF = {"attractions": "attractions", "food": "food", "transport": "transport", "weather": "weather", "budget": "budget", "culture": "culture"}
CLASSIC = {"attractions": "attractions", "food": "food", "transport": "transport", "weather": "weather", "budget": "budget", "culture": "culture", "city_info": "city_info"}
YES = re.compile(r"^\W*(?:oui|ouais|yes|ok|okay|d'accord|vas[- ]y|volontiers|avec plaisir|bien sur|wakha|ah|iyeh|iyah|go|allez)\b[\s!.,]*(?:s'il (?:te|vous) plait|merci|stp|svp|vas[- ]y|je veux bien)?\W*$")
NO = re.compile(r"^\W*(?:non|no|la|lla|pas maintenant|plus tard|non merci)\W*$")
ABOUT_MOROCCO = re.compile(r"\b(?:maroc|morocco|marocain\w*|lmaghrib|maghrib|lmghrib|au pays)\b")
NATIONAL = {"tenue", "ramadan", "argent", "negocier", "sante", "visa", "internet", "langues"}     # même réponse quelle que soit la ville
OTHER_TOWNS = re.compile(r"\b(?:dakhla|laayoune|nador|beni mellal|kenitra|larache|khouribga|settat|errachidia|tiznit|sidi ifni|tan[- ]tan|guelmim|berkane|berrechid|khemisset|midelt|khenifra|ouezzane|sidi kacem|taza|smara|boujdour|benguerir|mohammedia|sale|ksar el kebir)\b")
STOP = {"avec", "pour", "dans", "ville", "quel", "quelle", "quels", "quelles", "comment", "combien", "est-ce", "cette", "faire", "aller", "veux", "voudrais", "peux", "peut", "avoir", "plus",
        "moins", "tres", "bien", "bonne", "moi", "donne", "parle", "quoi", "sont", "etre", "savoir", "maroc", "trouver", "trouve", "existe", "quand", "faut", "chez", "vers", "entre", "aussi"}


def _suggest(city: City | None, ctx: dict, *first: str) -> list[str]:
    done = set(ctx.get("topics_done") or [])
    days = ctx.get("days") or 3
    out = [x for x in first if x]
    if city:
        out += [q for k, q in NEXT.items() if k not in done][:3]
        out.append(f"Planifie {days} jour{'s' if days > 1 else ''} à {city.name}")
    return list(dict.fromkeys(out))[:5]


def _offer(city: City, ctx: dict, text: str) -> str:
    """Termine par une proposition concrète : « oui » au tour suivant lance le programme."""
    if ctx.get("itinerary") or len(ctx.get("topics_done") or []) not in (1, 3):
        return text
    ctx["offer"] = "create"
    n = ctx.get("days")
    return text + f"\n\nVoulez-vous que je prépare un programme{f' de {n} jours' if n else ''} à {city.name} ?"


def recommend_turn(s: Session, ctx: dict, res) -> Turn:
    days, trav = ctx.get("days"), ctx.get("travelers") or 1
    crit = [f"{days} jours" if days else None, f"budget de {round(ctx['budget_amount'])} DH" if ctx.get("budget_amount") else None,
            "en " + A.MONTHS[ctx["month"] - 1] if ctx.get("month") else None]
    crit = [c for c in crit if c]
    lines = []
    for i, x in enumerate(res[:4], 1):
        g = guide.city(x.city.slug) or {}
        bits = [f"idéal pour {g['ideal']}" if g else None, f"durée conseillée : {g['days']}" if g else None, ", ".join(x.reasons[:3]) or None,
                f"budget moyen : environ {A.dh(x.city.budget_medium * (days or 1) * trav)} DH" + (f" pour {days} jours" if days else " par jour") + (f" à {trav}" if trav > 1 else "") + " (estimation)"]
        lines.append(f"{i}. {x.city.name} : {g.get('hook', '')}\n" + A.bullets(A.cap(b) for b in bits if b))
    txt = "Voici mes idées" + (f" ({', '.join(crit)})" if crit else "") + " :\n\n" + "\n\n".join(lines)
    top = res[0].city
    missing = "le nombre de jours" if not days else "le mois" if not ctx.get("month") else "vos envies (plage, montagne, culture…)" if not ctx.get("interests") else None
    txt += f"\n\nMon premier choix : {top.name}." + (f" Donnez-moi {missing} pour affiner." if missing else "")
    second = [f"Compare {top.name} et {res[1].city.name}"] if len(res) > 1 else []
    return Turn(txt, [f"Parle-moi {A.de(top.name)}", *second, f"Planifie {days or 3} jours à {top.name}"], [A.TEAM])


def _knowledge(s: Session, city: City, msg: str) -> tuple[str, list] | None:
    """Dernier recours : passage français de la base qui partage vraiment des mots avec la question."""
    words = {w[:6] for w in re.findall(r"[a-z]{4,}", normalize(msg)) if w not in STOP and w not in normalize(city.name)}
    if not words:
        return None
    best = None
    for h in retrieval.search(s, msg, city_id=city.id, k=40):
        if h.source not in ("Wikipédia", A.TEAM.source):
            continue
        n = sum(1 for w in words if w in normalize(h.text))
        if n and n >= len(words) / 2 and (best is None or n > best[0]):
            best = (n, h)
    if not best:
        return None
    return f"Voici ce que je sais à ce sujet pour {city.name} :\n\n{best[1].text}", [A.SourceOut(source=best[1].source, url=best[1].url)]


def _topic(s, city, topic, msg, ctx, near=None, offset=0, brief=False) -> tuple[str, list]:
    """Fiche d'un sujet ; mémorise la position pour « encore »."""
    more = 0
    if topic == "attractions":
        txt, src, more = A.attractions(s, city, msg, offset=offset, n=4 if brief else 6)
    elif topic == "food":
        txt, src, more = A.food(s, city, msg, offset=offset, near=near, brief=brief)
    elif topic == "accommodation":
        txt, src, more = A.accommodation(s, city, offset=offset, near=near, brief=brief)
    elif topic == "weather":
        txt, src = A.weather(s, city, ctx.get("_month"), msg)
    elif topic == "budget":
        txt, src = A.budget(s, city, ctx)
    elif topic in ("culture", "transport"):
        txt, src = getattr(A, topic)(s, city, msg)
    else:
        txt, src = getattr(A, topic)(s, city)
    ctx["more"] = {"topic": topic, "offset": more, "msg": msg[:200]} if more else None
    ctx["topics_done"] = list(dict.fromkeys((ctx.get("topics_done") or []) + [topic]))[-12:]
    return txt, src


def answer(s: Session, idx, msg: str, ctx: dict, ent: dict, intent: str, conf: float, offer: str | None):
    n = normalize(msg).replace("’", "'").strip()
    done = lambda t, i, c=0.95: _wrap(t, i, max(conf if i == intent else 0, c), ent, ctx, "fr")          # noqa: E731
    known = idx.lookup(str(ctx["city"])) if ctx.get("city") and not ctx.get("city_id") else None           # contexte fourni par Spring : nom seul
    if known:
        ctx["city_id"] = known.id
    current: City | None = idx.get(ctx["city_id"]) if ctx.get("city_id") else None
    said: City | None = idx.get(ent["city_id"]) if ent.get("city_id") else None
    if said is None and ent.get("unknown_city") is None and ABOUT_MOROCCO.search(n):
        current = None                                                                                     # « … au Maroc » : question générale
    ctx["language"] = "fr"
    for k in ("travelers", "month", "days"):
        if k in ent and rules.COST.search(n):
            ctx[k] = ent[k]

    if re.search(r"mois prochain|next month", n):
        ent["month"] = date.today().month % 12 + 1
    elif re.search(r"\bce mois\b|this month", n):
        ent["month"] = date.today().month

    # --- petites phrases
    if current and YES.match(n) and not ("merci" in n and not n.startswith(("oui", "ah", "yes"))) and (offer == "create" or (not ctx.get("itinerary") and not ctx.get("pending") and re.match(r"^\W*(?:oui|yes|ah|wakha|iyeh)", n))):
        ctx["last_intent"] = "create_itinerary"
        return _create(s, idx, current, ctx, ent, done)
    if offer and NO.match(n):
        return done(Turn("Pas de souci. Que voulez-vous savoir d'autre ?", _suggest(current, ctx)), "thanks")
    if rules.THANKS.match(n):
        ctx["pending"] = None
        return done(Turn("Avec plaisir ! " + (f"Je peux encore vous aider pour {current.name} : visites, repas, transport ou programme." if current else "Dites-moi une ville, un budget ou vos envies pour continuer."),
                         _suggest(current, ctx) or ["Où partir ce week-end ?", "Les incontournables du Maroc"]), "thanks")
    if rules.BYE.match(n):
        return done(Turn("Bon voyage, et à bientôt !"), "thanks")
    if rules.GREET.match(n):
        return done(Turn("Bonjour ! Je suis votre assistant voyage pour le Maroc.\n\nJe peux :\n" + A.bullets(
            ["présenter une ville : visites, restaurants, hébergement, plages, sécurité", "créer un programme jour par jour selon votre budget", "comparer deux villes ou vous proposer une destination", "calculer un budget ou un trajet"])
            + "\n\nPar exemple : « 3 jours à Fès avec 2500 DH » ou « où partir en mai ? ».", ["Les incontournables du Maroc", "Où partir en mai ?", "Planifie 3 jours à Marrakech"]), "greeting")

    if re.search(r"\b(?:tu es|t'es|vous etes|es[- ]tu|etes[- ]vous|c'est) qui\b|\bqui (?:es|etes)[- ](?:tu|vous)\b|\bton nom\b", n):
        return done(Turn("Je suis l'assistant voyage de Trip Planner, spécialisé dans le Maroc. Je réponds à partir de ma propre base : "
                         f"{s.query(City).count()} villes, leurs monuments, restaurants, hébergements, climat et distances. Quand je ne sais pas, je vous le dis.",
                         ["Les incontournables du Maroc", "Où partir en mai ?", "Planifie 3 jours à Marrakech"]), "help")
    if re.search(r"\b(?:numeros?|appeler|telephone)\b.*\b(?:police|urgence\w*|ambulance|pompiers?|gendarmerie|secours)\b|\burgences?\b", n):
        return done(Turn("Numéros d'urgence au Maroc :\n" + A.bullets(["Police (en ville) : 19", "Gendarmerie royale (hors des villes) : 177", "Pompiers et ambulance : 15"])
                         + "\n\nDepuis un téléphone portable étranger, le 112 fonctionne aussi.", _suggest(current, ctx), [A.TEAM]), "country_info")

    # --- « encore » : suite de la dernière liste
    more = ctx.get("more")
    if rules.MORE.match(n) and not said:
        if more and current:
            txt, src = _topic(s, current, more["topic"], more["msg"], ctx, offset=more["offset"])
            return done(Turn(txt, _suggest(current, ctx, "Encore" if ctx.get("more") else None), src), INTENT_OF.get(more["topic"], more["topic"]))
        if current and not ctx.get("itinerary"):
            return done(Turn(f"Je vous ai tout donné sur ce point. Quel autre sujet vous intéresse à {current.name} ?", _suggest(current, ctx)), ctx.get("last_intent") or "help")

    two = [c for c in (idx.get(ent.get("city_id")), idx.get(ent.get("city2_id"))) if c]
    site = guide.find_site(msg, prefer=(said or current).slug if (said or current) else None)
    site_city = s.query(City).filter_by(slug=site["city"]).one_or_none() if site else None
    if site and said and site_city and said.id != site_city.id and normalize(said.name) not in normalize(site["name"]):
        site = site_city = None                                                                            # « souks d'Agadir » : la ville citée gagne
    topics = rules.topics_in(msg)
    wants_plan = bool(rules.CREATE.search(n)) or (ent.get("days") and not topics and not rules.COST.search(n))
    modifying = bool(ctx.get("itinerary")) and (rules.MODIFY.search(n) or re.search(r"\bjour \d", n)) and not said
    if modifying or (rules.MODIFY.search(n) and intent == "modify_itinerary"):
        return None

    # --- deux villes : comparaison ou trajet
    if len(two) == 1 and said and current and said.id != current.id and re.search(r"\bcompar\w*|\bmieux que\b|difference", n):
        two = [current, said]                                                                              # « compare avec Meknès »
    if len(two) == 2:
        if re.search(r"\b(?:compar\w*|vs|versus|contre|ou|mieux|meilleur\w*|differences?|prefer\w*|choisir)\b", n) and not re.search(r"\b(?:aller|trajet|distance|train|bus|route|rejoindre)\b", n):
            ctx["city"], ctx["city_id"], ctx["pending"], ctx["last_intent"] = two[0].name, two[0].id, None, "compare_cities"
            txt, src = A.compare(s, *two)
            return done(Turn(txt, [f"Parle-moi {A.de(two[0].name)}", f"Parle-moi {A.de(two[1].name)}", f"Planifie 3 jours à {two[0].name}", f"Planifie 3 jours à {two[1].name}"], src), "compare_cities")
        if not wants_plan and rules.ROUTE.search(n):
            ordered = sorted(two, key=lambda c: 1 if re.search(rf"\b(?:a|vers|jusqu'a|pour|to)\s+{re.escape(normalize(c.name))}", n) else 0)
            ctx["city"], ctx["city_id"], ctx["pending"], ctx["last_intent"] = ordered[1].name, ordered[1].id, None, "transport"
            txt, src = A.route(s, *ordered)
            return done(Turn(txt, _suggest(ordered[1], ctx, f"Que voir à {ordered[1].name} ?"), src), "transport")

    # --- plusieurs villes, durée conseillée, idée de week-end
    many = re.search(r"\b(\d|deux|trois|quatre|cinq|plusieurs) villes\b", n)
    if not said and (many or re.search(r"\bcircuits?\b|road ?trip|tour du maroc|faire le tour", n)):
        k = {"deux": 2, "trois": 3, "quatre": 4, "cinq": 5}.get(many.group(1)) or (int(many.group(1)) if many.group(1).isdigit() else None) if many else None
        ctx["pending"], ctx["last_intent"] = None, "recommend_destination"
        if ent.get("days"):
            ctx["days"] = ent["days"]
        txt, src = A.circuits(s, ent.get("days"), k)
        return done(Turn(txt, ["Parle-moi de Fès", "Parle-moi d'Essaouira", "Planifie 3 jours à Marrakech"], src), "recommend_destination")
    if re.search(r"combien (?:de |d')?(?:jours?|temps|nuits?)", n) and (said or current) and len(two) < 2 and not re.search(r"route|trajet|aller|train|bus", n):
        c = said or current
        ctx["city"], ctx["city_id"], ctx["pending"], ctx["last_intent"] = c.name, c.id, None, "city_info"
        ctx["offer"] = "create"
        txt, src = A.stay(s, c)
        return done(Turn(txt + f"\n\nVoulez-vous que je prépare ce programme à {c.name} ?", _suggest(c, ctx, "Oui, prépare le programme"), src), "city_info")
    if not said and not site and current is None and not ent.get("unknown_city") and not guide.find_dish(msg) and (
            (ent.get("budget_amount") and not re.search(r"\bcombien\b|suffi\w*|assez", n)) or re.search(r"week-?end|vacances|\btu me conseilles? quoi\b|(?<!quand )\bpartir\b", n)
            or (not topics and ent.get("interests") and (ent.get("days") or ent.get("month")) and re.search(r"j'aime|j'adore|passion\w*|envie|fan de|interesse", n))) and not (guide.country_topic(msg) and not ent.get("interests")):
        if re.search(r"week-?end", n):
            ent.setdefault("days", 2)
        return _recommend(s, ctx, ent, msg, done)

    if said and current and said.id != current.id and len(two) < 2 and not topics and not wants_plan and re.search(r"\bloin\b|distance|trajet|kilometres|\bkm\b|combien (?:de temps|d'heures)", n):
        txt, src = A.route(s, current, said)                                                               # « c'est loin de Tanger ? » en parlant de Tétouan
        ctx["last_intent"] = "transport"
        return done(Turn(txt, _suggest(current, ctx, f"Parle-moi {A.de(said.name)}"), src), "transport")
    if re.search(r"fauteuil roulant|handicap\w*|mobilite reduite|\bpmr\b", n):
        return done(Turn("Je n'ai pas de données fiables sur l'accessibilité des lieux, donc je préfère ne pas vous garantir un site.\n\nQuelques repères :\n" + A.bullets(
            ["Les médinas ont souvent des pavés, des marches et des ruelles étroites.", "Agadir et Rabat ont de grandes promenades modernes et plates, plus faciles.", "Contactez l'hôtel avant de réserver : ascenseur, douche de plain-pied, largeur des portes."]),
            ["Parle-moi d'Agadir", "Parle-moi de Rabat"], [A.TEAM]), "country_info")
    if topics == ["shopping"] and not said and current is None and not site:
        txt, src = A.shopping_all(s, msg)
        return done(Turn(txt, ["Shopping à Marrakech", "Shopping à Fès", "Shopping à Safi"], src), "shopping")
    other = OTHER_TOWNS.search(n)
    if other and not said and not site:
        ctx["pending"] = "city"
        return done(Turn(f"Je n'ai pas encore de données sur {other.group(0).title()}, et je préfère ne rien inventer.\n\nVilles que je connais bien : " + ", ".join(sorted(c.name for c in idx.by_id.values())) + ".",
                         ["Où partir en mai ?", "Les incontournables du Maroc"]), "city_info")

    # --- destination à trouver
    if re.search(r"incontournables?|must.?see|plus (?:beaux|belles) (?:endroits|villes|lieux)", n) and current is None and not said:
        txt, src = A.must_see(s)
        return done(Turn(txt, ["Où partir en mai ?", "Compare Marrakech et Fès"], src), "recommend_destination")
    activity = any(re.search(rx, n) for rx, _, _ in SPECIAL)
    if (rules.RECOMMEND.search(n) or (activity and current is None and not wants_plan)) and not said and not site and not guide.find_dish(msg):
        return _recommend(s, ctx, ent, msg, done)

    # --- programme
    if wants_plan and not rules.COST.search(n) and not (site and rules.WHAT_IS.search(n)):
        base = said or site_city or (current if not ent.get("unknown_city") else None)
        if base:
            return _create(s, idx, base, ctx, ent, done, via=site if not said and site else None)
        return None

    # --- plat ou festival précis
    if not topics or not said:
        dish = guide.find_dish(msg)
        if dish and not site and not (said and "food" in topics):
            txt, src = A.dish_info(dish, s)
            if said:                                                                                       # « un bon tajine à Marrakech » : aussi des adresses
                ctx["city"], ctx["city_id"], ctx["pending"], ctx["last_topic"] = said.name, said.id, None, "food"
                adr, more_src = A.food(s, said, "restaurant marocain", brief=True)[:2]
                txt, src = f"{txt}\n\n{adr}", src + more_src
            return done(Turn(txt, _suggest(said or current, ctx, "Quels plats goûter au Maroc ?"), src), "food")
        ev = guide.find_event(msg)
        if ev:
            txt, src = A.event_info(ev, s)
            c = s.query(City).filter_by(slug=ev["city"]).one_or_none()
            return done(Turn(txt, [f"Parle-moi {A.de(c.name)}", f"Planifie 3 jours à {c.name}"] if c else [], src), "culture")

    # --- lieu précis (« c'est quoi le jardin Majorelle ? », « où manger près de Jemaa el-Fna ? »)
    if site and site_city:
        ctx["city"], ctx["city_id"], ctx["pending"] = site_city.name, site_city.id, None
        around = [t for t in topics if t in ("food", "accommodation")]
        if around and site["category"] != "cafe":
            parts, srcs = [], []
            for t in around:
                txt, src = _topic(s, site_city, t, "", ctx, near=site, brief=len(around) > 1)
                parts.append(txt)
                srcs += src
            ctx["last_intent"] = INTENT_OF.get(around[0], around[0])
            return done(Turn("\n\n".join(parts), _suggest(site_city, ctx), srcs), ctx["last_intent"])
        ctx["last_intent"] = "attractions"
        txt, src = A.place_info(s, site_city, site)
        return done(Turn(txt, _suggest(site_city, ctx, f"Où manger près de {re.sub(r' [(].*', '', site['name'])} ?"), src), "place_info")

    # --- questions sur le Maroc en général
    if not said and not ent.get("unknown_city"):
        key = guide.country_topic(msg)
        general = current is None
        if key and (general or key in NATIONAL) and not (current and key == "argent" and "budget" in topics):
            if key == "securite" and not topics or key != "saison" or general:
                txt = guide.data()["country"][key]["text"]
                return done(Turn(txt, _suggest(current, ctx) or ["Les incontournables du Maroc", "Où partir en mai ?", "Quels plats goûter au Maroc ?"], [A.TEAM]), "country_info")
        if general:
            if "culture" in topics and re.search(r"festival|moussem|evenement|fete", n):
                txt, src = A.events(s)
                return done(Turn(txt, ["Les incontournables du Maroc", "Où partir en mai ?"], src), "culture")
            if "budget" in topics:
                txt, src = A.overall_budget(s)
                return done(Turn(txt, ["Budget pour 4 jours à Fès", "Où partir pas cher ?"], src), "budget")
            if "food" in topics and (ABOUT_MOROCCO.search(n) or re.search(r"plats?|specialite|cuisine|gastronom", n)):
                txt, src = A.dishes()
                return done(Turn(txt, ["Où manger à Fès ?", "C'est quoi la tanjia ?"], src), "food")
            if "attractions" in topics and (ABOUT_MOROCCO.search(n) or "incontournable" in n):
                txt, src = A.must_see(s)
                return done(Turn(txt, ["Où partir en mai ?", "Compare Marrakech et Fès"], src), "recommend_destination")
            if set(topics) & {"beach", "nightlife", "family", "trips"} or (not topics and ent.get("interests") and intent != "create_itinerary"):
                return _recommend(s, ctx, ent, msg, done)

    if said and not topics and guide.country_topic(msg) in ("argent", "visa", "internet", "langues", "sante"):          # « payer par carte à Chefchaouen »
        ctx["city"], ctx["city_id"], ctx["pending"] = said.name, said.id, None
        return done(Turn(guide.data()["country"][guide.country_topic(msg)]["text"], _suggest(said, ctx), [A.TEAM]), "country_info")

    # --- fiche(s) sur une ville
    city = said or (current if not ent.get("unknown_city") else None)
    if city is None:
        if not topics and not ent.get("unknown_city") and not ctx.get("pending") and (conf < 0.6 or intent == "greeting") and not two:       # les vraies salutations sont déjà traitées
            return done(Turn("Je n'ai pas bien compris. Vous pouvez me demander par exemple :\n" + A.bullets(["« Que voir à Fès ? »", "« Où dormir à Essaouira ? »", "« 3 jours à Tanger avec 2000 DH »", "« Compare Agadir et Essaouira »"]),
                             ["Les incontournables du Maroc", "Où partir en mai ?", "Planifie 3 jours à Marrakech"]), "help", conf)
        if not topics or ent.get("unknown_city"):
            return None
        first = next((t for t in topics if t in CLASSIC), None)
        ctx["pending"], ctx["last_intent"] = "city", first or topics[0]
        return done(Turn("Pour quelle ville ? Par exemple : Marrakech, Fès, Tanger, Agadir ou Chefchaouen.", ["Marrakech", "Fès", "Tanger", "Agadir"]), first or topics[0])
    if said and said is not current:
        ctx["topics_done"], ctx["more"] = [], None
    if not topics:
        if said and re.search(r"\b(?:non|plutot|en fait|pardon|je voulais dire)\b", n) and ctx.get("last_intent") in CLASSIC:
            topics = [ctx["last_intent"]]
        elif said and re.match(r"^\W*et\b", n) and ctx.get("last_topic"):
            topics = [ctx["last_topic"]]                                                                    # « et à Rabat ? » : même question, autre ville
        elif ctx.get("pending") == "city" and said and ctx.get("last_intent"):
            topics = [ctx["last_intent"]]
        elif said and (rules.WHAT_IS.search(n) or intent in ("city_info", "out_of_scope", "help", "greeting") or conf < 0.6 or len(n.split()) <= 3):
            topics = ["city_info"]
        elif intent in CLASSIC and conf >= settings.confidence_threshold:
            topics = [intent]
        else:
            got = _knowledge(s, city, msg)
            if got:
                return done(Turn(got[0], _suggest(city, ctx), got[1]), "city_info", 0.6)
            return None
    if topics == ["create_itinerary"]:
        return None
    ctx["city"], ctx["city_id"], ctx["pending"] = city.name, city.id, None
    for k in ("travelers", "budget_amount", "days"):
        if k in ent:
            ctx[k] = ent[k]
    ctx["_month"] = ent.get("month") or (ent["season_months"][1] if ent.get("season_months") else None)
    if ent.get("month"):
        ctx["month"] = ent["month"]
    topics = topics[:3]
    parts, srcs = [], []
    for t in topics:
        txt, src = _topic(s, city, t, msg, ctx, brief=len(topics) > 1)
        parts.append(txt)
        srcs += [x for x in src if x not in srcs]
    ctx.pop("_month", None)
    ctx["last_topic"] = topics[0]
    ctx["last_intent"] = topics[0]
    text = _offer(city, ctx, "\n\n".join(parts))
    first = "Oui, prépare le programme" if ctx.get("offer") else "Encore" if ctx.get("more") else None
    return done(Turn(text, _suggest(city, ctx, first), srcs), INTENT_OF.get(topics[0], topics[0]))


SPECIAL = [  # activité précise -> villes où elle se pratique vraiment (source : guide de l'équipe)
    (r"\bsurf\w*", ["agadir", "essaouira", "safi", "asilah"], "beach"), (r"kite\w*|planche a voile|windsurf", ["essaouira", "agadir"], "sport"),
    (r"\bdeserts?\b|dunes?|dromadaires?|chameaux?|bivouac|sahara", ["merzouga", "zagora", "ouarzazate"], "nature"), (r"\bski\w*|neige", ["ifrane"], "nature"),
    (r"randonn\w*|trek\w*|hiking", ["chefchaouen", "ifrane", "al-hoceima", "marrakech"], "nature"), (r"montagnes?", ["ifrane", "chefchaouen", "al-hoceima"], "nature"),
    (r"cinema|studios?|kasbahs?", ["ouarzazate", "zagora"], "culture"), (r"villes? imperiales?", ["fes", "marrakech", "meknes", "rabat"], "history"),
    (r"romantique|lune de miel|couple", ["marrakech", "chefchaouen", "essaouira", "merzouga"], "relax"), (r"calme|tranquille|repos\w*|loin de la foule", ["chefchaouen", "asilah", "essaouira", "ifrane", "taroudant"], "relax"),
    (r"faire la fete|vie nocturne|boites? de nuit|\bbars?\b|\bclubs?\b", ["marrakech", "casablanca", "agadir", "tanger"], "nightlife"),
    (r"poterie|ceramique", ["safi", "fes"], "shopping"), (r"plages?|\bmer\b|baignade|nager", ["agadir", "al-hoceima", "essaouira", "el-jadida", "asilah", "tetouan"], "beach")]


def _recommend(s, ctx, ent, msg, done):
    from . import recommend as reco
    if ent.get("budget_amount") is not None:
        from .dialog import to_mad
        ctx["budget_amount"] = to_mad(ent["budget_amount"], ent.get("currency") or "MAD")
    for k in ("days", "travelers", "month", "style"):
        if k in ent:
            ctx[k] = ent[k]
    if ent.get("season_months") and not ent.get("month"):
        ctx["month"] = ent["season_months"][1]
    interests = ent.get("interests") or ent_mod.extract_interests(msg)
    if interests:
        ctx["interests"] = interests
    out = set(ctx.get("excluded") or [])
    res = reco.recommend(s, budget_total=ctx.get("budget_amount"), currency="MAD", days=ctx.get("days"), travelers=ctx.get("travelers") or 1, interests=ctx.get("interests") or [],
                         month=ctx.get("month"), style=ctx.get("style"), limit=20, lang="fr")
    res = [x for x in res if x.city.name not in out]
    votes: dict[str, float] = {}                                                      # une activité citée passe avant le score général
    for rx, slugs, _ in SPECIAL:
        if re.search(rx, normalize(msg)):
            for i, sl in enumerate(slugs):
                votes[sl] = votes.get(sl, 0) + 1 - 0.08 * i
    if votes:
        res = sorted(res, key=lambda x: -(votes.get(x.city.slug, 0) + 0.4 * x.score))
        res = [x for x in res if x.city.slug in votes] or res
    ctx["pending"], ctx["last_intent"], ctx["currency"] = None, "recommend_destination", "MAD"
    return done(recommend_turn(s, ctx, res), "recommend_destination")


def _create(s, idx, city, ctx, ent, done, via=None):
    """Prépare le contexte puis délègue la création du programme à dialog._create."""
    from . import dialog
    if ent.get("budget_amount") is not None:
        ctx["budget_amount"] = dialog.to_mad(ent["budget_amount"], ent.get("currency") or "MAD")
    for k in ("days", "travelers", "month", "style", "pace", "start_date", "interests"):
        if k in ent:
            ctx[k] = ent[k]
    ctx["currency"], ctx["city"], ctx["city_id"] = "MAD", city.name, city.id
    ctx["pending"], ctx["last_intent"] = None, "create_itinerary"
    turn = dialog._create(s, idx, city, ctx, ent, "", "fr", 0)
    if via:
        turn.reply = f"{via['name']} est près de {city.name} : je prends cette ville comme base.\n\n{turn.reply}"
    return done(turn, "create_itinerary")
