"""Tests for the starter Recipe & Meal Planner."""

import json

import pytest

from recipe_utils import (
    filter_by_category,
    load_config,
    load_recipes,
    random_recipe,
    search_by_ingredient,
    search_by_name,
    scale_recipe
)


def test_search_by_name_finds_partial_match():
    recipes = [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Berry Smoothie", "category": "Snack"},
    ]
    result = search_by_name(recipes, "chicken")
    assert result == [{"name": "Chicken Alfredo", "category": "Dinner"}]


def test_search_by_name_is_case_insensitive():
    recipes = [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Berry Smoothie", "category": "Snack"},
    ]
    result = search_by_name(recipes, "SMOOTHIE")
    assert result == [{"name": "Berry Smoothie", "category": "Snack"}]


def test_search_by_name_returns_empty_list_when_no_match():
    recipes = [{"name": "Chicken Alfredo", "category": "Dinner"}]
    assert search_by_name(recipes, "pizza") == []


def test_filter_by_category_returns_matching_recipes():
    recipes = [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Berry Smoothie", "category": "Snack"},
        {"name": "Tomato Pasta", "category": "Dinner"},
    ]
    result = filter_by_category(recipes, "Dinner")
    assert result == [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Tomato Pasta", "category": "Dinner"},
    ]


def test_filter_by_category_is_case_insensitive():
    recipes = [{"name": "Chicken Alfredo", "category": "Dinner"}]
    assert filter_by_category(recipes, "dinner") == [
        {"name": "Chicken Alfredo", "category": "Dinner"}
    ]


def test_load_config_reads_json(tmp_path):
    config_file = tmp_path / "config.json"
    config_file.write_text(
        json.dumps(
            {
                "app_title": "Test Planner",
                "recipe_file": "recipes.json",
                "default_servings": 2,
            }
        ),
        encoding="utf-8",
    )
    result = load_config(config_file)
    assert result["app_title"] == "Test Planner"
    assert result["default_servings"] == 2


def test_load_recipes_reads_json(tmp_path):
    recipe_file = tmp_path / "recipes.json"
    sample = [
        {
            "name": "Test Recipe",
            "category": "Lunch",
            "servings": 2,
            "prep_time": 5,
            "cook_time": 10,
            "ingredients": [],
        }
    ]
    recipe_file.write_text(json.dumps(sample), encoding="utf-8")
    assert load_recipes(recipe_file) == sample

@pytest.fixture
def sample_recipes():
    return [
        {"name": "Chicken Alfredo", "ingredients": [{"name": "chicken breast"}, {"name": "fettuccine"}]},
        {"name": "Berry Smoothie", "ingredients": [{"name": "strawberries"}, {"name": "milk"}]},
    ]
@pytest.mark.parametrize(
    "search_term, expected_names",
    [
        ("milk", ["Berry Smoothie"]),          # exact match
        ("chicken", ["Chicken Alfredo"]),      # partial match
        ("FETTUCCINE", ["Chicken Alfredo"]),   # case-insensitive
    ],
)
def test_search_by_ingredient_finds_matches(sample_recipes, search_term, expected_names):
    result = search_by_ingredient(sample_recipes, search_term)
    assert [r["name"] for r in result] == expected_names

def test_search_by_ingredient_returns_empty_list_when_no_match(sample_recipes):
    assert search_by_ingredient(sample_recipes, "salmon") == []

def test_random_recipe_returns_recipe_from_list(sample_recipes):
    result = random_recipe(sample_recipes)
    assert result in sample_recipes

def test_random_recipe_returns_none_for_empty_list():
    assert random_recipe([]) is None

def test_random_recipe_returns_only_recipe_in_single_item_list():
    recipes = [{"name": "Berry Smoothie", "ingredients": []}]
    assert random_recipe(recipes) == recipes[0]

@pytest.fixture
def pancakes():
    return {
        "name": "Pancakes",
        "servings": 4,
        "ingredients": [
            {"name": "flour", "quantity": 2, "unit": "cups"},
            {"name": "milk", "quantity": 1.5, "unit": "cups"},
        ],
    }

@pytest.mark.parametrize(
    "new_servings, expected_flour, expected_milk",
    [
        (8, 4, 3),        # scale up
        (2, 1, 0.75),     # scale down
        (4, 2, 1.5),      # same servings (boundary)
        (1, 0.5, 0.38),   # smallest valid servings, rounded to 2 places
    ],
)

def test_scale_recipe_scales_quantities(pancakes, new_servings, expected_flour, expected_milk):
    result = scale_recipe(pancakes, new_servings)
    assert result["servings"] == new_servings
    assert result["ingredients"][0]["quantity"] == expected_flour
    assert result["ingredients"][1]["quantity"] == expected_milk

def test_scale_recipe_does_not_change_original(pancakes):
    scale_recipe(pancakes, 8)
    assert pancakes["servings"] == 4
    assert pancakes["ingredients"][0]["quantity"] == 2

def test_scale_recipe_with_no_ingredients():
    recipe = {"name": "Water", "servings": 1, "ingredients": []}
    assert scale_recipe(recipe, 3)["ingredients"] == []

@pytest.mark.parametrize("bad_servings", [0, -2, 2.5, "4", None])
def test_scale_recipe_rejects_invalid_servings(pancakes, bad_servings):
    with pytest.raises(ValueError):
        scale_recipe(pancakes, bad_servings)