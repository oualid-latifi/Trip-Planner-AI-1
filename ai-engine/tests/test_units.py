"""Tests unitaires : horaires OSM, extraction d'entités, jeton interne."""
from fastapi.testclient import TestClient

from app.nlu import entities
from app.services import hours


def test_hours_known_unknown_and_unsupported():
    assert hours.is_open("Mo-Su 09:00-18:00", 0, 10 * 60) is True
    assert hours.is_open("Mo-Fr 09:00-18:00", 5, 10 * 60) is False           # samedi fermé
    assert hours.is_open("Mo-Su 09:00-18:00", 2, 17 * 60 + 45, 60) is False  # la visite dépasserait la fermeture
    assert hours.is_open("sunrise-sunset", 1, 600) is None                    # format non géré : inconnu, jamais deviné
    assert hours.is_open(None, 1, 600) is None


def test_money_and_currency():
    assert entities.extract_money("budget 3000 MAD") == (3000, "MAD")
    amount, cur = entities.extract_money("j'ai 500 euros")
    assert amount == 500 and cur == "EUR"
    assert entities.extract_money("rien de chiffré")[0] is None


def test_duration_words_and_digits():
    assert entities.extract_duration("3 days") == 3
    assert entities.extract_duration("une semaine") == 7
    assert entities.extract_duration("hello") is None


def test_internal_token_is_enforced(monkeypatch):
    from app import main
    from app.config import settings
    monkeypatch.setattr(settings, "internal_token", "secret-test")
    c = TestClient(main.create_app())
    assert c.get("/health").status_code == 200                              # public
    assert c.get("/v1/cities").status_code == 401                           # sans jeton
    assert c.get("/v1/cities", headers={"X-Internal-Token": "mauvais"}).status_code == 401
    assert c.get("/v1/cities", headers={"X-Internal-Token": "secret-test"}).status_code == 200


def test_langue_par_defaut_francaise_et_anglais_reconnu():
    from app.nlu.intents import detect_language
    assert detect_language("bghit nmchi l marrakech 3 jours") == "fr"
    assert detect_language("bghit nmchi l marrakech") == "fr"
    assert detect_language("plan 3 days in Rome") == "en"


def test_ville_refusee_par_l_utilisateur():
    from app.nlu.entities import excluded_cities
    from app.nlu.gazetteer import static_index
    index = static_index()
    ids = excluded_cities("je ne veux pas aller à Marrakech, propose autre chose", index)
    assert [index.get(i).name for i in ids] == ["Marrakech"]
    assert excluded_cities("un hôtel pas cher à Essaouira", index) == []


def test_jeu_de_donnees_charge_au_demarrage(client):
    from app.db import City, session
    from app.main import create_app
    from data_pipeline.load import ensure_dataset
    with session() as s:
        assert {c.country_code for c in s.query(City)} == {"MA"}
        s.query(City).filter_by(slug="agadir").update({"slug": "ancienne-ville"})
        s.commit()
    with TestClient(create_app()) as c:                                     # villes différentes : rechargement
        assert c.get("/health").json()["cities"] == 20
    assert ensure_dataset() is False                                        # déjà à jour : rien à faire


def test_ville_hors_maroc_non_inventee(client):
    for message in ("planifie 3 jours à Paris", "plan 3 days in Tokyo"):
        r = client.post("/v1/chat", json={"message": message}).json()
        assert r["itinerary"] is None
