"""Questions réelles (français, darija) avec le sujet attendu. Sert à comparer deux versions du moteur : python -m eval.smart_cases [port].

Forme : (question, contexte ville ou None, intentions acceptées, mots dont un au moins doit figurer dans la réponse)
"""
from __future__ import annotations

import json
import sys
import urllib.request

CASES = [
    ("parle-moi de Fès", None, {"city_info"}, ["médina"]),
    ("que visiter à Marrakech ?", None, {"attractions"}, ["Majorelle", "Jemaa"]),
    ("est-ce que Marrakech est dangereux ?", None, {"safety", "culture"}, ["police", "guides", "guide officiel"]),
    ("plages à Agadir", None, {"beach", "attractions"}, ["Plage d'Agadir", "plage"]),
    ("où dormir à Chefchaouen ?", None, {"accommodation"}, ["quartier", "hébergement", "maisons d'hôtes"]),
    ("shopping à Marrakech", None, {"shopping"}, ["souk"]),
    ("c'est quoi le Jardin Majorelle ?", None, {"place_info", "attractions"}, ["jardin botanique", "Majorelle est"]),
    ("combien coûte un voyage de 4 jours à Rabat ?", None, {"budget"}, ["économique", "petit budget"]),
    ("comment aller de Marrakech à Essaouira ?", None, {"transport"}, ["km,"]),
    ("traditions au Maroc", None, {"country_info", "culture"}, ["thé"]),
    ("merci", None, {"thanks", "greeting"}, ["plaisir"]),
    ("compare Agadir et Essaouira", None, {"compare_cities"}, ["Idéal", "idéal"]),
    ("propose une destination calme en montagne", None, {"recommend_destination"}, ["Chefchaouen", "Ifrane"]),
    ("que faire avec des enfants à Rabat ?", None, {"family", "attractions"}, ["zoologique", "Zoo"]),
    ("météo à Agadir en juillet", None, {"weather"}, ["26", "33"]),
    ("où manger des pizzas à Casablanca ?", None, {"food"}, ["pizza", "italien"]),
    ("que voir et où manger à Fès ?", None, {"attractions"}, ["pastilla", "Pastilla"]),
    ("c'est quoi la tanjia ?", None, {"food"}, ["Marrakech"]),
    ("quand partir au Maroc ?", None, {"country_info", "weather", "recommend_destination"}, ["Printemps", "automne"]),
    ("faut-il un visa pour le Maroc ?", None, {"country_info"}, ["90 jours"]),
    ("comment s'habiller au Maroc ?", None, {"country_info", "culture"}, ["épaules"]),
    ("où manger près de Jemaa el-Fna ?", None, {"food"}, ["proches"]),
    ("excursions depuis Marrakech", None, {"trips", "attractions"}, ["Ourika"]),
    ("sortir le soir à Tanger", None, {"nightlife"}, ["soir"]),
    ("où faire du surf ?", None, {"recommend_destination", "beach"}, ["Agadir", "Essaouira"]),
    ("quels festivals à Essaouira ?", None, {"culture"}, ["Gnaoua"]),
    ("Volubilis c'est loin ?", None, {"place_info"}, ["Meknès"]),
    ("horaires de la mosquée Hassan II", None, {"place_info"}, ["Hassan II"]),
    ("distance entre Fès et Meknès", None, {"transport"}, ["km,"]),
    ("Fès ou Marrakech, lequel choisir ?", None, {"compare_cities"}, ["choisissez"]),
    ("je veux voir le désert", None, {"recommend_destination"}, ["Merzouga"]),
    ("les incontournables du Maroc", None, {"recommend_destination", "attractions"}, ["Marrakech"]),
    ("quels plats goûter au Maroc ?", None, {"food"}, ["Tajine"]),
    ("faut-il laisser un pourboire ?", None, {"country_info", "culture"}, ["5 à 10"]),
    ("quel est le meilleur mois pour visiter Merzouga ?", None, {"weather"}, ["Meilleurs mois"]),
    ("planifie 3 jours à Meknès", None, {"create_itinerary"}, ["Jour 1"]),
    ("un week-end à Tanger avec 1500 dh", None, {"create_itinerary"}, ["Jour 1"]),
    ("je veux passer 3 jours à Taghazout", None, {"create_itinerary"}, ["Agadir"]),
    ("quoi acheter à Safi", None, {"shopping"}, ["poterie"]),
    ("hôtels à Ouarzazate", None, {"accommodation"}, ["Taourirt", "héberg"]),
    ("parle-moi de Paris", None, {"city_info"}, ["pas"]),
    ("raconte-moi une blague", None, {"out_of_scope"}, []),
    # suite de conversation
    ("et pour manger ?", "Fès", {"food"}, ["Fès"]),
    ("et la sécurité ?", "Marrakech", {"safety"}, ["guide officiel", "faux guides"]),
    ("il fait chaud en août ?", "Marrakech", {"weather"}, ["août"]),
    ("combien ça coûte ?", "Agadir", {"budget"}, ["DH"]),
    ("où dormir ?", "Essaouira", {"accommodation"}, ["Médina"]),
    ("on peut se baigner ?", "Al Hoceïma", {"beach"}, ["Quemado"]),
    ("et à Rabat ?", "Fès", {"city_info", "attractions", "food"}, ["Rabat"]),
    # darija
    ("bghit nmchi l tanja 2 iyam", None, {"create_itinerary"}, ["Jour 1"]),
    ("fin nakol f fes", None, {"food"}, ["pastilla", "Pastilla"]),
    ("chno nchouf f marrakech", None, {"attractions"}, ["Majorelle"]),
    ("fin n3es f chaouen", None, {"accommodation"}, ["Médina"]),
    ("ch7al khasni dyal flouss f agadir 3 iyam", None, {"budget"}, ["économique"]),
    ("kifach nmchi mn casa l marrakech", None, {"transport"}, ["km,"]),
    ("wach marrakech khatar", None, {"safety"}, ["police"]),
    ("3tini programme dyal 3 iyam f chefchaouen", None, {"create_itinerary"}, ["Jour 1"]),
    ("fin nsafer f sif m3a wladi", None, {"recommend_destination"}, ["1."]),
    ("chno houwa jaw f ifrane f décembre", None, {"weather"}, ["décembre"]),
    ("bghit nchri zarbiya f fes", None, {"shopping"}, ["cuir"]),
    ("chokran bzaf", None, {"thanks"}, ["plaisir"]),
    ("bghit chi blasa fiha lb7er", None, {"recommend_destination", "beach"}, ["Agadir", "Essaouira", "Hoceïma"]),
    ("goul liya 3la essaouira", None, {"city_info"}, ["Mogador"]),
    ("salam", None, {"greeting"}, []),
    ("ach n9der ndir f agadir m3a drari sghar", None, {"family"}, ["Crocoparc"]),
    # deuxième série : questions formulées librement, ajoutées après un premier essai
    ("je pars avec ma copine en avril, budget 4000 dh pour 5 jours, tu me conseilles quoi ?", None, {"recommend_destination"}, ["1."]),
    ("je suis une fille seule, c'est risqué ?", None, {"country_info", "safety"}, ["police"]),
    ("quel temps à Essaouira le mois prochain ?", None, {"weather"}, ["Moyenne"]),
    ("un bon tajine à Marrakech", None, {"food"}, ["Adresses « marocain »", "adresses"]),
    ("ch7al b3ida ifrane 3la fes", None, {"transport"}, ["km,"]),
    ("3tini chi plan l weekend", None, {"recommend_destination"}, ["1."]),
    ("je voudrais visiter 2 villes en une semaine", None, {"recommend_destination"}, ["nuits"]),
    ("combien de jours pour visiter Rabat ?", None, {"city_info"}, ["je conseille 2 jours"]),
    ("numéro de la police", None, {"country_info"}, ["19"]),
    ("agadir wla essaouira", None, {"compare_cities"}, ["choisissez"]),
    ("wach kayn train l chefchaouen", None, {"transport"}, ["pas de liaison"]),
    ("c'est quoi la capitale de la France", None, {"out_of_scope"}, []),
    # troisième série
    ("parle-moi de la ville bleue", None, {"city_info"}, ["Chefchaouen"]),
    ("c'est loin de Tanger ?", "Tétouan", {"transport"}, ["km,"]),
    ("je veux une mdina hadya bla ziham", None, {"recommend_destination"}, ["Asilah", "Chefchaouen"]),
    ("chno a7san wa9t nmchi l zagora", None, {"weather"}, ["Meilleurs mois"]),
    ("où acheter du cuir", None, {"shopping"}, ["Fès"]),
    ("je suis en fauteuil roulant, quelle ville ?", None, {"country_info"}, ["accessibilité"]),
    ("est ce qu'il neige à Ifrane en janvier", None, {"weather"}, ["Neige"]),
    ("où voir des singes ?", None, {"place_info"}, ["Gouraud"]),
    ("asdfgh", None, {"help"}, ["pas bien compris"]),
    ("j'aime l'histoire et la photo, 5 jours en octobre", None, {"recommend_destination"}, ["1."]),
    ("je veux aller à Dakhla", None, {"city_info"}, ["pas encore de données"]),
    ("wach n9der nkhlas b carte f chaouen", None, {"country_info"}, ["carte"]),
    ("que faire à Marrakech un jour de pluie", None, {"attractions"}, ["musée"]),
    # quatrième série
    ("qui a construit la mosquée hassan 2", None, {"place_info"}, ["1993"]),
    ("où voir le coucher de soleil à Agadir", None, {"attractions"}, ["Oufella"]),
    ("3tini blays zwinin f tetouan", None, {"attractions"}, ["Médina"]),
    ("ch7al khasni dyal iyam ?", "Merzouga", {"city_info"}, ["je conseille"]),
    ("ok merci", "Merzouga", {"thanks"}, ["plaisir"]),
    ("fès en 1 jour", None, {"create_itinerary"}, ["programme de 1 jour "]),
    ("2 jours à Chefchaouen avec 1200 dh", None, {"create_itinerary"}, ["Médina bleue"]),
    ("compare avec Meknès", "Fès", {"compare_cities"}, ["choisissez Fès"]),
    ("wach lma dyal robini mzyan", None, {"country_info"}, ["eau"]),
    ("est-ce que je peux boire de l'alcool", None, {"country_info"}, ["autorisé"]),
    # anglais : l'ancien comportement doit rester
    ("plan 3 days in Marrakech", None, {"create_itinerary"}, ["3-day"]),
    ("where to eat in Rabat?", None, {"food"}, ["Rabat"]),
    ("tell me about Essaouira", None, {"city_info"}, ["Essaouira"]),
    ("compare Fez and Marrakech", None, {"compare_cities"}, ["Marrakech"]),
]


def run(chat) -> list[tuple]:
    bad = []
    for q, city, intents, words in CASES:
        r = chat({"message": q, "context": {"city": city, "last_intent": "city_info"} if city else {}})
        ok_i, ok_w = r["intent"] in intents, not words or any(w.lower() in r["reply"].lower() for w in words)
        if not (ok_i and ok_w):
            bad.append((q, r["intent"], ok_i, ok_w, r["reply"][:110].replace("\n", " / ")))
    return bad


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    url = f"http://127.0.0.1:{sys.argv[1] if len(sys.argv) > 1 else 8000}/v1/chat"

    def chat(body):
        q = urllib.request.Request(url, json.dumps(body).encode(), {"Content-Type": "application/json"})
        return json.load(urllib.request.urlopen(q, timeout=30))
    bad = run(chat)
    for b in bad:
        print("✗", *b, sep=" | ")
    print(f"{len(CASES) - len(bad)}/{len(CASES)} réussis ; intention correcte : {len(CASES) - sum(not b[2] for b in bad)}/{len(CASES)}")
