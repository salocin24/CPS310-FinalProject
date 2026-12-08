# Developer Tool Exploration

## Tool 1: Ruff (Code Quality)

### What problem does this tool solve?

Ruff is a fast Python linter and formatter. It catches style problems, unused code, and common mistakes before they cause trouble, which keeps a codebase consistent and easier to read.

### How did I use it?

I added `ruff` to `requirements.txt` and installed it with `pip install -r requirements.txt`. I then ran `ruff check .` on the project and saved the output to `before_ruff.txt` before changing anything.

### What did it find, change, or automate?

Ruff found 2 issues, both rule `I001` (import block is un-sorted or un-formatted):

- `app.py`: a long single-line import from `recipe_utils` that was not sorted alphabetically.
- `test_recipe_utils.py`: the same unsorted import, plus no blank line separating the standard library import (`json`) from the third-party import (`pytest`).

### What did I change in response?

I ran `ruff check . --fix`, which sorted the imports alphabetically, split them into one name per line, and grouped standard library and third-party imports separately. I reran `pytest` to confirm all tests still passed.

### Before and After

| Measurement | Before | After |
| --- | --- | --- |
| Ruff violations | 2 | 0 |

Evidence: `before_ruff.txt` ("Found 2 errors") and `after_ruff.txt` ("All checks passed!"). A screenshot was submitted to Blackboard.

### Would I use this tool again?

Yes. It runs instantly and fixes most issues automatically, so there's almost no cost to using it. On a bigger project or a team project it would keep everyone's code consistent without arguing about style.

---

## Tool 2: pytest-cov (Testing)

### What problem does this tool solve?

pytest-cov measures how much of the code actually runs during the tests. Passing tests don't mean much if they skip large parts of the program, and coverage shows exactly which lines are never tested.

### How did I use it?

I added `pytest-cov` to `requirements.txt` and installed it. I ran `pytest --cov --cov-report=term-missing`, which prints the coverage percentage for each file and the line numbers that were never executed. I saved the results to `coverage_before.txt` and `coverage_after.txt`.

### What did it find, change, or automate?

Coverage showed that `recipe_utils.py` was already at 100%, but `app.py` was at **0%**: none of the menu, display, or recipe-selection code was tested. My first run also measured the test file itself, which inflated the total to 51%, so for the after run I measured only `app` and `recipe_utils`.

### What did I change in response?

I created `test_app.py` with 4 tests. They use pytest's `monkeypatch` to fake user input and `capsys` to check printed output:

- selecting a valid recipe displays its details
- entering a non-number shows "Invalid selection."
- the main menu handles options 1–5, an invalid option, and Exit
- option 6 suggests a random meal

### Before and After

| Measurement | Before | After |
| --- | --- | --- |
| `app.py` coverage | 0% | 93% |
| `recipe_utils.py` coverage | 100% | 100% |
| Passing tests | 14 | 18 |

Evidence: `coverage_before.txt` and `coverage_after.txt`. A screenshot was submitted to Blackboard. The 5 lines still missed in `app.py` are mostly empty-list checks and the `if __name__ == "__main__"` line.

### Would I use this tool again?

Yes. It showed right away that the whole user-facing part of the app had no tests, which I wouldn't have noticed just by seeing tests pass. It's an easy way to find where tests are needed most.

---

## Overall Reflection

pytest-cov provided the most value. Ruff only found two import-ordering issues, which were cosmetic. pytest-cov revealed that the entire `app.py` file had no test coverage, and fixing that took the file from 0% to 93% and added tests that would catch real bugs in the menu.