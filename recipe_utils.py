"""Utility functions for the Recipe & Meal Planner."""

import copy
import json
import random


def load_config(filename):
    """Load application configuration from a JSON file."""
    with open(filename, encoding="utf-8") as file:
        return json.load(file)


def load_recipes(filename):
    """Load recipe data from a JSON file."""
    with open(filename, encoding="utf-8") as file:
        return json.load(file)


def search_by_name(recipes, search_term):
    """Return recipes whose names contain the search term."""
    search_term = search_term.lower()
    return [
        recipe
        for recipe in recipes
        if search_term in recipe["name"].lower()
    ]


def filter_by_category(recipes, category):
    """Return recipes that match the requested category."""
    category = category.lower()
    return [
        recipe
        for recipe in recipes
        if recipe["category"].lower() == category
    ]

def search_by_ingredient(recipes, ingredient):
    """Returns recipes that contain the given ingredient"""
    ingredient = ingredient.lower()
    matches = []

    for recipe in recipes:
        for item in recipe["ingredients"]:
            if ingredient in item["name"].lower():
                matches.append(recipe)
                break
    return matches

def random_recipe(recipes):
    """Returns a randomly selected recipe, or None if there are no recipes."""
    if not recipes:
        return None
    return random.choice(recipes)

def scale_recipe(recipe, new_servings):
    """Return a copy of the recipe with ingredient quantities scaled to new_servings.
    The original recipe is not changed. Raises ValueError if new_servings is not
    a positive whole number.
    """
    if not isinstance(new_servings, int):
        raise ValueError("Servings must be a whole number.")
    if new_servings <= 0:
        raise ValueError("Servings must be greater than 0.")

    factor = new_servings / recipe["servings"]
    scaled = copy.deepcopy(recipe)
    scaled["servings"] = new_servings
    for item in scaled["ingredients"]:
        item["quantity"] = round(item["quantity"] * factor, 2)
    return scaled