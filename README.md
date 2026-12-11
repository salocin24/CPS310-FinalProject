# CPS 310 Final Project
## Recipe & Meal Planner

A command-line Recipe & Meal Planner built in Python, extended from the CPS 310 starter project. You can browse, search and filter recipes, get a random meal suggestion, and scale a recipe to a different number of servings.

## Features

### Starter features
- Load recipe data and configuration from JSON
- List all recipes
- Search recipes by name
- Filter recipes by category
- View recipe details

### New features
| Feature | Category | Status |
| --- | --- | --- |
| Search by Ingredient | Recipe Management | Complete |
| Random Meal Suggestion | Meal Planning | Complete |
| Scale Recipes by Servings | Grocery / Calculations | Complete |

- **Search by Ingredient**: enter an ingredient to find every recipe that uses it. Case-insensitive, and partial matches work ("chicken" finds "chicken breast").
- **Random Meal Suggestion**: get a randomly selected recipe from the collection, with its full details.
- **Scale Recipes by Servings**: pick a recipe and enter a new number of servings. Every ingredient quantity is adjusted to match (for example, 4 servings to 2 halves each quantity). Servings must be a whole number greater than 0.

## Project Structure
| File | Purpose |
| --- | --- |
| `app.py` | Main menu and user input |
| `recipe_utils.py` | Recipe logic (loading, searching, filtering, scaling) |
| `recipes.json` | Recipe data |
| `config.json` | App settings (title, recipe file, default servings) |
| `test_app.py`, `test_recipe_utils.py` | pytest test suite |
| `requirements.txt` | Python dependencies |
| `Dockerfile`, `.dockerignore` | Container setup |
| `.github/workflows/tests.yml` | GitHub Actions CI workflow |

## Requirements
- Python 3.12 or newer
- Docker Desktop (optional, only needed to run in a container)

## Setup

### Windows
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

## Run the App
```bash
python app.py
```
(Use `python3` on macOS / Linux.)

## Configuration
Settings live in `config.json`:
- `app_title`: title shown at the top of the menu
- `recipe_file`: path to the recipe data file
- `default_servings`: default serving size

No API keys, passwords or other secrets are needed to run the project.

## Run Tests
```bash
python -m pytest -v
```

With a coverage report:
```bash
python -m pytest --cov
```

## Run with Docker
Build the image:
```bash
docker build -t recipe-planner .
```

Run the app (`-it` is required because the app reads keyboard input):
```bash
docker run -it --rm recipe-planner
```

Run the tests inside the container:
```bash
docker run --rm recipe-planner python -m pytest -v
```

## Continuous Integration
GitHub Actions (`.github/workflows/tests.yml`) runs the full pytest suite automatically on every pull request and push to `master`.

## Development Workflow
Planned work is tracked in GitHub Issues. Each feature or fix is built on its own branch, merged through a pull request after tests pass, and linked to its Issue.