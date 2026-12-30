"""Réponses détaillées en français et en darija : questions réelles, suites de conversation, honnêteté des données."""
import re

import pytest

from app.nlu import rules
from eval.smart_cases import CASES, run


def say(client, message, ctx=None):
    r = client.post("/v1/chat", json={"message": message, "context": ctx or {}})
    assert r.status_code == 200, r.text
    return r.json()


def test_questions_reelles(client):
    bad = run(lambda body: client.post("/v1/chat", json=body).json())
    assert len(CASES) - len(bad) >= 0.95 * len(CASES), bad


def test_encore_donne_la_suite_sans_repeter(client):
    r1 = say(client, "que voir à Marrakech ?")
    r2 = say(client, "encore", r1["context"])
    lieux = lambda r: {x.split(" (")[0] for x in re.findall(r"^• (.+)$", r["reply"], re.M)}          # noqa: E731
    assert lieux(r1) and lieux(r2) and not lieux(r1) & lieux(r2)


def test_oui_lance_le_programme_propose(client):
    r1 = say(client, "que voir à Fès ?")
    assert "Voulez-vous" in r1["reply"]
    r2 = say(client, "oui", r1["context"])
    assert r2["context"]["pending"] == "days"
    r3 = say(client, "3", r2["context"])
    assert len(r3["itinerary"]["days"]) == 3 and "Jour 1" in r3["reply"]


def test_meme_question_pour_une_autre_ville(client):
    r1 = say(client, "où manger à Fès ?")
    r2 = say(client, "et à Rabat ?", r1["context"])
    assert r2["intent"] == "food" and "Rabat" in r2["reply"]


def test_reponses_en_francais(client):
    for q in ("parle-moi de Marrakech", "où manger à Essaouira ?", "comment aller à Agadir ?", "conseils pour Fès"):
        assert not re.search(r"\b(the|and|with|city of)\b", say(client, q)["reply"]), q


def test_meteo_en_direct_non_inventee(client):
    assert "en direct" in say(client, "quel temps fait-il aujourd'hui à Rabat ?")["reply"]


@pytest.mark.parametrize("darija, attendu", [("fin nakol f fes", "ou manger a fes"), ("bghit nmchi l tanja 2 iyam", "je veux voyager a tanja 2 jours")])
def test_darija(darija, attendu):
    assert rules.darija_to_french(darija) == (attendu, True)


def test_le_francais_n_est_pas_modifie():
    for q in ("Où manger à Fès ?", "Planifie 3 jours à Marrakech", "Je veux aller à la plage"):
        assert rules.darija_to_french(q) == (q, False)


def test_aucun_jour_vide_dans_les_programmes(client):
    """Chaque journée d'un programme court contient au moins une vraie visite, sans chevauchement d'horaires."""
    from app.db import City, session
    from app.services import itinerary
    minutes = lambda t: int(t[:2]) * 60 + int(t[3:])                                                    # noqa: E731
    with session() as s:
        for city in s.query(City).all():
            plan, _ = itinerary.generate(s, city, days=3, start_date=None, budget_total=None, currency="MAD", travelers=1, interests=[], pace="balanced", lang="fr")
            for day in plan["days"]:
                acts = day["activities"]
                assert any(a["category"] != "FOOD" and not a["name"].startswith("Temps libre") for a in acts), (city.name, day["dayNumber"])
                for a, b in zip(acts, acts[1:]):
                    assert minutes(a["startTime"]) + a["durationMinutes"] <= minutes(b["startTime"]), (city.name, day["dayNumber"], a["name"])


def test_proposition_oubliee_apres_un_autre_sujet(client):
    """Comme le backend : le nouveau contexte est fusionné dans l'ancien. Une ancienne proposition ne doit pas ressortir."""
    ctx = {}
    for q in ("que voir à Fès ?", "où manger ?"):
        ctx.update(say(client, q, ctx)["context"])
    assert ctx["offer"] is None and ctx["pending"] is None
    ctx.update(say(client, "planifie 2 jours à Rabat", ctx)["context"])
    r = say(client, "non", ctx)
    assert "Pas de souci" not in r["reply"]
