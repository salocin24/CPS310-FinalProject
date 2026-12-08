"""Tests for the Recipe & Meal Planner menu (app.py)."""

import app

SAMPLE = {
    "name": "Pancakes",
    "category": "Breakfast",
    "servings": 4,
    "prep_time": 10,
    "cook_time": 15,
    "ingredients": [{"name": "flour", "quantity": 2, "unit": "cups"}],
}


def feed_input(monkeypatch, *answers):
    """Replace input() so it returns the given answers in order."""
    it = iter(answers)
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(it))


def test_choose_recipe_valid(monkeypatch, capsys):
    feed_input(monkeypatch, "1")
    app.choose_recipe([SAMPLE])
    out = capsys.readouterr().out
    assert "1. Pancakes (Breakfast)" in out
    assert "- 2 cups flour" in out


def test_choose_recipe_invalid(monkeypatch, capsys):
    feed_input(monkeypatch, "abc")
    app.choose_recipe([SAMPLE])
    assert "Invalid selection." in capsys.readouterr().out


def test_main_menu_options(monkeypatch, capsys):
    # list, search name, filter category, view #1, search ingredient, bad option, exit
    feed_input(monkeypatch, "1", "2", "a", "3", "x", "4", "1", "5", "a", "9", "7")
    app.main()
    out = capsys.readouterr().out
    assert "Invalid option. Please choose 1-7." in out
    assert "Goodbye!" in out


def test_main_random_meal(monkeypatch, capsys):
    feed_input(monkeypatch, "6", "7")
    app.main()
    assert "How about this one?" in capsys.readouterr().out