"""CPS 310 Recipe & Meal Planner starter application."""

from recipe_utils import (
    filter_by_category,
    load_config,
    load_recipes,
    random_recipe,
    search_by_ingredient,
    search_by_name,
    scale_recipe
)


def display_recipe(recipe):
    """Display one recipe in a readable format."""
    print(f"\n{recipe['name']}")
    print("-" * len(recipe["name"]))
    print(f"Category: {recipe['category']}")
    print(f"Servings: {recipe['servings']}")
    print(f"Prep time: {recipe['prep_time']} minutes")
    print(f"Cook time: {recipe['cook_time']} minutes")
    print("Ingredients:")
    for ingredient in recipe["ingredients"]:
        print(f"- {ingredient['quantity']} {ingredient['unit']} {ingredient['name']}")


def list_recipes(recipes):
    """Display a numbered list of recipe names."""
    if not recipes:
        print("\nNo recipes found.")
        return

    print("\nRecipes")
    print("-------")
    for index, recipe in enumerate(recipes, start=1):
        print(f"{index}. {recipe['name']} ({recipe['category']})")


def choose_recipe(recipes):
    """Prompt the user to select and view a recipe."""
    list_recipes(recipes)
    if not recipes:
        return

    try:
        selection = int(input("\nEnter recipe number: "))
    except ValueError:
        print("Invalid selection.")
        return

    if selection < 1 or selection > len(recipes):
        print("Invalid selection.")
        return

    display_recipe(recipes[selection - 1])

def scale_recipe_menu(recipes):
    """Prompt the user to pick a recipe and a serving size, then show the scaled recipe"""
    list_recipes(recipes)
    if not recipes:
        return

    try:
        selection = int(input("\nEnter recipe number: "))
    except ValueError:
        print("Invalid selection.")
        return

    if selection < 1 or selection > len(recipes):
        print("Invalid selection.")
        return

    try:
        servings = int(input("Enter new number of servings: "))
        scaled = scale_recipe(recipes[selection - 1], servings)
    except ValueError:
        print("Servings must be a whole number greater than 0.")
        return
    display_recipe(scaled)

def main():
    """Run the starter Recipe & Meal Planner."""
    config = load_config("config.json")
    recipes = load_recipes(config["recipe_file"])

    while True:
        print(f"\n{config['app_title']}")
        print("=" * len(config["app_title"]))
        print("1. List all recipes")
        print("2. Search recipes by name")
        print("3. Filter recipes by category")
        print("4. View recipe details")
        print("5. Search recipes by ingredient")
        print("6. Suggest a random meal")
        print("7. Scale a recipe by servings")
        print("8. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            list_recipes(recipes)
        elif choice == "2":
            term = input("Enter recipe name: ").strip()
            list_recipes(search_by_name(recipes, term))
        elif choice == "3":
            category = input("Enter category: ").strip()
            list_recipes(filter_by_category(recipes, category))
        elif choice == "4":
            choose_recipe(recipes)
        elif choice == "5":
            ingredient = input("Enter ingredient: ").strip()
            list_recipes(search_by_ingredient(recipes, ingredient))
        elif choice == "6":
            recipe = random_recipe(recipes)
            if recipe is None:
                print("\nNo recipes available.")
            else:
                print("\nHow about this one?")
                display_recipe(recipe)
            break
        elif choice == "7":
            scale_recipe_menu(recipes)
        elif choice == "8":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-8.")


if __name__ == "__main__":
    main()
