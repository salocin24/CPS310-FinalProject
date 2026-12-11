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
    feed_input(monkeypatch, "1", "2", "a", "3", "x", "4", "1", "5", "a", "9", "8")
    app.main()
    out = capsys.readouterr().out
    assert "Invalid option. Please choose 1-8." in out
    assert "Goodbye!" in out


def test_main_random_meal(monkeypatch, capsys):
    feed_input(monkeypatch, "6", "8")
    app.main()
    out = capsys.readouterr().out
    assert "How about this one?" in out
    assert "Goodbye!" in out

def test_scale_recipe_menu_valid(monkeypatch, capsys):
    feed_input(monkeypatch, "1", "8")
    app.scale_recipe_menu([SAMPLE])
    out = capsys.readouterr().out
    assert "Servings: 8" in out
    assert "- 4.0 cups flour" in out

def test_scale_recipe_menu_invalid_recipe_number(monkeypatch, capsys):
    feed_input(monkeypatch, "5")
    app.scale_recipe_menu([SAMPLE])
    assert "Invalid selection." in capsys.readouterr().out


def test_scale_recipe_menu_invalid_servings(monkeypatch, capsys):
    feed_input(monkeypatch, "1", "zero")
    app.scale_recipe_menu([SAMPLE])
    assert "Servings must be a whole number greater than 0." in capsys.readouterr().out


def test_scale_recipe_menu_zero_servings(monkeypatch, capsys):
    feed_input(monkeypatch, "1", "0")
    app.scale_recipe_menu([SAMPLE])
    assert "Servings must be a whole number greater than 0." in capsys.readouterr().out


def test_main_scale_option(monkeypatch, capsys):
    feed_input(monkeypatch, "7", "1", "2", "8")
    app.main()
    out = capsys.readouterr().out
    assert "Servings: 2" in out
    assert "Goodbye!" in out