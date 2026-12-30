"""Compréhension par règles, appliquée AVANT le classifieur : darija (lettres latines) -> français, puis repérage des sujets demandés.

Le classifieur ne connaît que 14 intentions ; les règles ajoutent l'hébergement, le shopping, la sécurité, la plage, etc. et permettent
de répondre à plusieurs sujets dans un même message (« que voir et où manger à Fès ? »).
"""
from __future__ import annotations

import re

from .embeddings import normalize

# ----------------------------------------------------------------------------- darija
_DARIJA = [  # (motif sur le texte normalisé, traduction)
    (r"\b(?:fin|feen|fine|fayn|win)\s+(?:n|na|nqder n|n9der n|ymken n|imken n)?(?:akol|akl|akel|akoul|akul|akl[ou]|aklo)\w*", "ou manger"),
    (r"\b(?:fin|feen|fayn)\s+(?:n|na|n9der n|nqder n|ymken n)?(?:n3es|ne3s|n3as|nbat|bat|naam|skon|sken)\w*", "ou dormir"),
    (r"\b(?:chno|chnou|chnu|ach|ash|achno|chnahiya|ashno|shno)\s+(?:n|na|n9der n|nqder n|ymken n|kayn ma|ghadi n)?(?:chouf|chof|shof|shouf|zour|zor|dir|diro|tchaf|ytchaf)\w*", "que voir"),
    (r"\b(?:fin|feen|fayn)\s+(?:n|na|n9der n|nqder n|ymken n|ghadi n)?(?:mchi|mchiw|msh[iy]|safer|safar|sfer|dowz|dewez|sayef)\w*", "ou partir"),
    (r"\b(?:fin|feen|fayn)\s+(?:kayn|kayna|kaynin|ja|jat|jaya|kayji|katji)\b", "ou se trouve"),
    (r"\b(?:kifach|kifash|kifch|kif)\s+(?:n|na|n9der n|nqder n|ymken n|ghadi n)?(?:mchi|mchiw|mshi|wsel|wsl|wasel|wslo|safer|tn99el|tne99el)\w*", "comment aller"),
    (r"\b(?:ch7al|chhal|chehal|sh7al)\s+(?:b3id\w*|kayn(?: mn| bin)?(?=.*\b(?:bin|l|7ta)\b))", "quelle distance"), (r"\b(?:ch7al|chhal|chehal|sh7al)\s+(?:khas\w* )?(?:mn |men |d |dyal )?(?:nhar|yom|youm|iyam|ayam)\b", "combien de jours"),
    (r"\b(?:blays|blayes|bla[iy]ss|blasa|blassa|lblasa|lblays)\s+(?:zwin\w*|zwine\w*)\b", "lieux a voir"),
    (r"\b(?:ch7al|chhal|chehal|bch7al|bchhal|bchehal|b ch7al|sh7al|taman|tamane|ttaman)\b", "combien coute"),
    (r"\b(?:3lach|3lash)\b", "pourquoi"), (r"\b(?:imta|emta|fo9ach|foqach|fuqash|fo9ash|waqtach)\b", "quand"),
    (r"\b(?:bghit|bghiit|bghina|baghi|bagha|baghyin|baghin|bghet)\b", "je veux"), (r"\b(?:bla|bghir)\b", "sans"),
    (r"\b(?:nmchi|nemchi|nmchiw|nemshi|nsafer|nsafro|nsafar|nmshi|nzor|nzour|nduwz|ndewez|ndowz|ndouz)\b", "voyager"), (r"\b(?:3tini|3tina|a3tini|a3tiny|ateni|3tiny)\b", "donne moi"),
    (r"\b(?:goul liya|gol liya|golya|gouliya|goliya|9ol liya|qol liya|hder liya|hdar liya|3awd liya)\b", "parle moi"), (r"\b(?:chno|chnou|chnu|chnahiya|achno|ashno|shno|chnou huwa|chno hiya)\b", "c'est quoi"),
    (r"\b(?:sayeb|sayb|saweb|wjed|wejed|9ad|qad|dir|nadem|nedem)\s+(?:liya|lia|lina)\b", "planifie"), (r"\b(?:brnamaj|barnamaj|birnamaj|bernamej)\b", "programme"),
    (r"\b(?:yumayn|youmayn|yomayn|yomaine|youmayne|nharin|nharayn)\b", "2 jours"), (r"\b(?:tlata|tlt|telt|tlet|tleta)\s+(?=(?:iyam|ayam|d|jours|yam))", "3 "),
    (r"\b(?:rb3|reb3|rab3|arba3|reb3a|rb3a)\s+(?=(?:iyam|ayam|d|jours|yam))", "4 "), (r"\b(?:khms|khems|khmsa|khamsa)\s+(?=(?:iyam|ayam|d|jours|yam))", "5 "),
    (r"\b(?:joj|jouj|juj|zouj)\s+(?=(?:iyam|ayam|d|jours|yam|dyal))", "2 "), (r"\bd(?:yal)?\s+(?=(?:iyam|ayam|yam)\b)", ""), (r"\b(?:iyam|ayam|iyyam|yam|liyam|nharat)\b", "jours"),
    (r"\b(?:simana|semana|smana|osbou3)\b", "1 semaine"), (r"\b(?:makla|lmakla|mekla|makli|lmakli)\b", "manger"), (r"\b(?:b7er|bhar|lb7er|lbhar|b7ar|lb7ar|chat|lchat|plaj)\b", "plage"),
    (r"\b(?:jbel|jbal|ljbal|ljbel|ljbala|jbala)\b", "montagne"), (r"\b(?:sa7ra|sahra|ssa7ra|ssahra|s7ra)\b", "desert"), (r"\b(?:jow|ljow|jaw|ljaw|jew|ljew|lwa9t kifach|ta9s|taqs|lta9s)\b", "meteo"),
    (r"\b(?:rkhis|rkhiss|rkhisa|rkhas|rkhiso)\b", "pas cher"), (r"\b(?:ghali|ghalia|ghalya)\b", "cher"), (r"\b(?:khatar|khatira|khatir|khatera)\b", "dangereux"),
    (r"\b(?:drari sghar|wlidati|wladi|lwlad|dreri|wlad|lwlidat|sghar)\b", "enfants"), (r"\b(?:3a2ila|3aila|l3a2ila|familti|l3aila|3ayla)\b", "famille"), (r"\b(?:floss|flouss|flous|lflous)\b", "argent"),
    (r"\b(?:mdina|lmdina|mdoun|modon|lmodon)\b", "ville"), (r"\b(?:tran|ttran|lmachina|machina)\b", "train"), (r"\b(?:kar|lkar|tobis|ttobis|tobiss)\b", "bus"),
    (r"\b(?:otil|lotil|outil|lotel|lotil)\b", "hotel"), (r"\b(?:nchri|nechri|ntsowe9|nts9a|ntse9a|nchriw)\w*\b", "acheter"), (r"\b(?:nakol|naklo|nakl|nakel|nakoul)\b", "manger"),
    (r"\b(?:nchof|nchouf|nchofo|nshof|nshouf)\b", "voir"), (r"\b(?:lil|llil|b lil|blil)\b", "le soir"), (r"\b(?:3afak|afak|3afakom)\b", "s'il te plait"), (r"\b(?:chokran|choukran|shokran|chkran|chukran)\b", "merci"),
    (r"\b(?:bslama|beslama|besslama)\b", "au revoir"), (r"\b(?:salam|slm|salam 3likom|salam alaykoum|ssalam|ahlan|labas)\b", "bonjour"), (r"\b(?:3la|3an)\b", "sur"), (r"\b(?:bin|bine|binat)\b", "entre"),
    (r"\b(?:a7san|ahsan|7san|hsan|a7sen) (?:wa9t|waqt|we9t|wa9t)\b", "meilleur moment"), (r"\b(?:wa9t|we9t|waqt)\b", "moment"), (r"\b(?:hadya|hadia|hani|mrta7a|mrtaha)\b", "calme"),
    (r"\b(?:ziham|z7am|zham|sda3)\b", "foule"), (r"\b(?:l?7out|l?hout)\b", "poisson"), (r"\blma\b", "eau"), (r"\brobini\b", "robinet"), (r"\b(?:nkhlas|nkhles|nkhalas|nkhellas)\b", "payer"), (r"\bb (?:la )?carte\b", "par carte"),
    (r"\b(?:ola|wla|awla|wela)\b", "ou"), (r"\b(?:7san|hsan|a7san|ahsan|7sen|hsen)\b", "meilleur"), (r"\b(?:bzaf|bezaf|bzzaf|bezzaf)\b", "beaucoup"), (r"\b(?:zwin|zwina|zwinin|zouin)\b", "beau"),
    (r"\b(?:bach|bash)\b", "pour"), (r"\b(?:m3a)\b", "avec"), (r"\b(?:kayn|kayna|kaynin)\b", "il y a"), (r"\b(?:tari9|triq|tri9|ttri9)\b", "route"), (r"\b(?:b3id|b3ida)\b", "loin"), (r"\b(?:yanayr|ynayer)\b", "janvier"), (r"\b(?:fbrayr|febrayer)\b", "fevrier"),
    (r"\bmars\b", "mars"), (r"\b(?:abril|ibril)\b", "avril"), (r"\b(?:mayo|may)\b", "mai"), (r"\b(?:yunyu|younyou)\b", "juin"), (r"\b(?:yulyuz|youlyouz)\b", "juillet"), (r"\b(?:ghocht|ghucht)\b", "aout"),
    (r"\b(?:chotanbir|chutanbir)\b", "septembre"), (r"\boktobr\b", "octobre"), (r"\b(?:nowanbir|nuwanbir)\b", "novembre"), (r"\b(?:dojanbir|dujanbir)\b", "decembre"),
]
_DARIJA = [(re.compile(rx), fr) for rx, fr in _DARIJA]
_STRONG = re.compile(r"\b(?:hadya|ziham|bla|mdina|lmdina|blays|blasa|lblasa|wla|awla|b3ida?|ghadi|fin|fayn|chno|chnou|chnu|achno|ch7al|chhal|bch7al|bghit|bghina|baghi|kifach|kifash|3tini|3lach|imta|fo9ach|nmchi|nsafer|nakol|naklo|nchof|nchouf|iyam|"
                     r"yumayn|youmayn|nharin|simana|bzaf|zwina|zwin|wach|dyal|3la|m3a|bach|liya|makla|lmakla|b7er|lb7er|bhar|rkhis|chokran|choukran|salam|bslama|sayeb|wjed|kayn|kayna)\b")


def darija_to_french(text: str) -> tuple[str, bool]:
    """Traduit les tournures darija courantes. Sans marqueur net de darija, le texte est rendu tel quel."""
    n = normalize(text).replace("’", "'")
    if not _STRONG.search(n):
        return text, False
    for rx, fr in _DARIJA:
        n = rx.sub(fr, n)
    n = re.sub(r"(?:(?<=\s)|^)(?:l|f|b|d|dyal)\s+(?=\w)", lambda m: "a " if m.group(0).strip() in ("l", "f") else "de ", n)
    return re.sub(r"\s+", " ", n).strip(), True


# ----------------------------------------------------------------------------- sujets
TOPICS = {  # ordre = ordre de présentation dans une réponse à plusieurs sujets
    "attractions": r"coucher de soleil|lever de soleil|belles? vues?|panoramas?|que (?:voir|visiter|faire)|quoi (?:voir|visiter|faire)|a voir|a visiter|a faire\b|visiter quoi|lieux? (?:a|touristique|incontournable)|incontournable|monuments?|musees?|activites?|sites? touristique|endroits? (?:a|interessant|beaux)|attractions?|choses a|things to (?:do|see)|what (?:to|can i|should i) (?:see|do|visit)|museums?|palais\b|places to (?:see|visit)",
    "beach": r"plages?|baignade|se baigner|nager|bord de mer|surf\w*|kitesurf|beach\w*|swim\w*",
    "food": r"manger|restaurants?|restos?|cuisine|plats?|specialites?|gastronom\w+|diner|dejeuner|petit.dejeuner|gouter|cafes?\b|street food|where to eat|what to eat|food|eat\b|dishes|pizza|sushi|vegetarien\w*|vegan|poissons?",
    "accommodation": r"dormir|hotels?|riads?|hebergement|loger|logement|auberges?|hostels?|quartiers? (?:ou|pour|choisir|conseille)|quel quartier|passer la nuit|where to stay|accommodation|sleep|airbnb|maisons? d'hotes?|bivouac",
    "shopping": r"shopping|souks?\b|acheter|achats?|souvenirs?|artisanat|boutiques?|marches?\b(?! a pied)|cadeaux?|buy\b|markets?",
    "safety": r"danger\w*|securit\w+|\bsure?s?\b(?= (?:pour|la nuit|le soir|\?|de))|est[- ](?:elle|il|ce) sure?|arnaques?|vols?\b(?! (?:pour|vers|direct))|agression|safe\w*|scams?|femme seule|voyager seule",
    "family": r"enfants?|famille|bebe|kids|children|family|familial\w*|ados?\b",
    "nightlife": r"faire la fete|le soir|vie nocturne|sortir|boites?|night ?life|bars?\b|clubs?\b|soirees?|ambiance",
    "transport": r"transports?|se deplacer|comment (?:aller|venir|arriver|se rendre|rejoindre|circuler)|aeroport|gare\b|taxis?|tramway|tram\b|\bbus\b|trains?\b|get (?:to|around)|airport|location de voiture|parking",
    "weather": r"quel temps|temps (?:a|en|au)\b|mois prochain|meteo|climat|temperature|pluie|pleut|il fait (?:chaud|froid|beau)|temps (?:fait|qu'il)|neige|weather|rain|temperature|fait-il|quand (?:partir|aller|venir|visiter)|meilleure? (?:periode|saison|mois|moment)|quelle saison|quel mois|best (?:time|month)|when to",
    "budget": r"combien coute|budget|prix|tarifs?|cout\b|couts\b|coute\w*|combien (?:d'argent|ca|faut|dois|prevoir)|cher\b|chere\b|how much|cost\w*|expensive|depenses?",
    "culture": r"tradition\w*|culture\b|coutumes?|festivals?|moussems?|evenements?|fetes?|ramadan|habiller|tenue|vetements?|politesse|pourboires?|histoire de|religion|mosquees?|customs?|dress|tipp?ing|etiquette",
    "trips": r"excursions?|aux alentours|alentours|environs|autour d\w+|a proximite|escapades?|day trips?|pres de|a cote de|around (?=\w+)|randonnees?|hiking",
    "practical": r"conseils?|astuces?|infos? pratiques?|que savoir|a savoir|tips|advice|eviter|precautions?",
}
_TOPICS = {k: re.compile(rf"(?<![a-z])(?:{v})(?![a-z])") for k, v in TOPICS.items()}
THANKS = re.compile(r"^\W*(?:merci|thanks?|thank you|super|parfait|genial|excellent|top|cool|d'accord|ok(?:ay)?|nickel|great|perfect)\b(?:[\s,!.]*(?:merci|beaucoup|bien|you|a toi|a vous|c'est|parfait|super|bravo|so much|a lot|infiniment|mille fois|tres|gentil))*\W*$")
BYE = re.compile(r"^\W*(?:au revoir|bye|goodbye|a bientot|bonne (?:journee|soiree|nuit)|a plus|adieu)\b.{0,20}$")
GREET = re.compile(r"^\W*(?:bonjour|bonsoir|salut|coucou|hello|hi|hey|salam)\b[\s!.,?]*(?:ca va|comment vas tu|comment allez vous|labas|bonjour)?\W*$")
CREATE = re.compile(r"\b(?:planifi\w*|programm\w*|itinerair\w*|organis\w*|prepar\w*|plan (?:me |a |my |\d)|itinerary|cree\w*|genere\w*|construis|sejour de|voyage de|week-?end a|days? in|jours? a|jours? au|jours? en|semaines? a|weeks? in)\b")
COST = re.compile(r"\b(?:combien|quel budget|prix|cout\w*|how much|budget (?:pour|faut|necessaire|prevoir|for)|cost)\b")
MODIFY = re.compile(r"\b(?:ajout\w*|rajout\w*|remplac\w*|supprim\w*|enlev\w*|retir\w*|allege\w*|rends?|raccourci\w*|invers\w*|echang\w*|chang(?:e|er|ez) (?:le|la|un)|moins cher|plus tranquille|make (?:it|day)|add\b|replace|remove|swap|shorten|cheaper)\b")
RECOMMEND = re.compile(r"\b(?:ou (?:partir|voyager|aller en vacances)|quelles? (?:destination|ville)s?(?! est)|(?:propose|suggere|conseille|recommande|donne)\w*[- ](?:moi |nous )?(?:une |des |un |quelques |moi )*(?:destination|ville|idee|endroit)s?|"
                       r"idees? de (?:destination|voyage|ville|week)|where (?:should|can|to) (?:i |we )?(?:go|travel)|suggest|recommend|une destination|destinations?)\b")
ROUTE = re.compile(r"\b(?:aller|route|trajet|distance|km|kilometres|combien de temps|duree|train|bus|voiture|rejoindre|se rendre|depuis|from|how far|how long|get from|combien d'heures|loin|entre)\b")
MORE = re.compile(r"^\W*(?:(?:et )?(?:encore|autres?|d'autres|la suite|plus|more|others?|continue|suivants?|zid|zidni|khrin)\b.{0,25}|(?:donne|montre|propose)\w*[- ]?(?:moi|m'en)?\s*(?:en )?(?:d'autres|encore|plus|la suite).{0,20}|plus de (?:details|choix|lieux|adresses|resultats).{0,15})$")
WHAT_IS = re.compile(r"\b(?:c'est quoi|qu'est[- ]ce que?|parle[- ]?(?:moi|nous)?|dis[- ]m'en|raconte|presente|decris|infos? sur|histoire d|ou se trouve|ou est|ou sont|horaires?|ouvert\w*|tell me about|what is|where is|details?|combien coute|prix|tarif|entree|vaut|visiter|interessant)\b")


_NICKNAMES = [(re.compile(rf"(?i)\b(?:la |le )?{k}\b"), v) for k, v in {
    "(?:ville|perle) bleue": "Chefchaouen", "ville ocre": "Marrakech", "ville rouge": "Marrakech", "petite suisse": "Ifrane", "ville du d[ée]troit": "Tanger",
    "colombe blanche": "Tétouan", "capitale du maroc": "Rabat", "cit[ée] des aliz[ée]s": "Essaouira"}.items()]


def nicknames(text: str) -> str:
    """« la ville bleue » -> « Chefchaouen » (surnoms courants des villes)."""
    for rx, city in _NICKNAMES:
        text = rx.sub(city, text)
    return text


def topics_in(text: str) -> list[str]:
    n = normalize(text).replace("’", "'")
    n = re.sub(r"\b(?:pas|not) (?:trop )?(?:cher|expensive)\b", " ", n)           # « pas cher » = style, pas une question de prix
    found = [k for k, rx in _TOPICS.items() if rx.search(n)]
    if "family" in found and "attractions" in found:
        found.remove("attractions")                                              # « que faire avec des enfants » = un seul sujet
    if "beach" in found and "attractions" in found:
        found.remove("attractions")
    if "nightlife" in found and ("food" in found or "attractions" in found) and re.search(r"\ble soir\b", n):
        found = [k for k in found if k not in (("attractions",) if "attractions" in found else ("nightlife",))]
    if "trips" in found and "attractions" in found:
        found.remove("attractions")
    if "weather" in found and "attractions" in found and re.search(r"(?:jours?|temps|cas) de pluie|(?:s'il|quand il|il) pleut", n):
        found.remove("weather")                                                  # « que faire un jour de pluie » : on cherche des lieux couverts
    if "nightlife" in found and "culture" in found and "faire la fete" in n:
        found.remove("culture")
    if "practical" in found and len(found) > 1:
        found.remove("practical")
    return sorted(found, key=lambda k: _TOPICS[k].search(n).start())             # dans l'ordre de la question


def is_question_about_cost(text: str) -> bool:
    return bool(COST.search(normalize(text)))
