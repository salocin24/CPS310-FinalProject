# Final Project Reflection

## 1. Project Summary
**Which three features did you choose? What does each feature do in your final project?**

**Response:**
- **Search by Ingredient** (menu option 5, `search_by_ingredient()`): the user enters an ingredient and gets every recipe that contains it. The search is case-insensitive and matches partial names, so "chicken" finds "chicken breast".
- **Random Meal Suggestion** (menu option 6, `random_recipe()`): shows one randomly chosen recipe with its full details, then returns to the menu. If there are no recipes it returns `None` and the app prints "No recipes available." instead of crashing.
- **Scale Recipes by Servings** (menu option 7, `scale_recipe()`): the user picks a recipe and enters a new number of servings, and every ingredient quantity is multiplied by `new_servings / original servings` and rounded to 2 decimals. It returns a scaled copy, so the original recipe is never changed. Servings must be a whole number greater than 0; anything else raises `ValueError`, and the menu shows an error message.

## 2. Feature Challenge
**Which feature was the most difficult to implement? What specifically made it challenging?**

**Response:**
Scale Recipes by Servings. There were three tricky parts:
- **Not changing the original recipe.** Recipes contain a list of ingredient dictionaries, so a normal copy would still share those inner dictionaries, and scaling one recipe would permanently change the data the rest of the app uses. I used `copy.deepcopy()` so the scaled recipe is completely separate.
- **Validation.** I had to decide what counts as valid input. I settled on positive whole numbers, rejecting 0, negatives, decimals, text and `None`.
- **Fitting it into the menu.** Adding option 7 pushed Exit to option 8, which broke the existing menu tests that typed "7" to exit and expected the message "Please choose 1-7." Adding one feature meant updating several unrelated tests.

## 3. Git Workflow
**Identify one branch and one pull request that best represent your development process. What work happened there, and why did you separate that work from `main`?**

**Response:**
Branch `feature/scale-recipes` and PR #[12] (Closes #3). I built the feature in two commits: first the `scale_recipe()` function with its tests, then the menu option and the menu-test updates. While testing locally I found a mistake (the invalid-option message still said "1-7"), fixed it, and used `git commit --fixup` and `git rebase --autosquash` to fold the fixes into the right commits before pushing, so the history stayed clean. I opened the PR with a description of the changes and tests, CI ran on it, and I merged once it passed.

I kept this work off `master` because `master` is supposed to be the stable version at all times. On the branch I could break things, like the renumbered menu breaking tests, without affecting the working app, and the PR gave CI a chance to check everything before it was merged.

## 4. Commit Quality
**Identify one commit from your history that you think is especially good. What makes it a useful commit?**

**Response:**
Commit `1df446d`, "Fix random meal option exiting the app (#13)". It's useful because:
- **It does one thing.** It removes the stray `break` that made option 6 quit the app.
- **It includes the test change that proves the fix.** It adds `assert "Goodbye!" in out` to `test_main_random_meal`, which only passes if the menu keeps running after a suggestion.
- **It's easy to trace.** The message says what was fixed, and `#13` links it to the Issue that describes the bug.

Someone reading the history later can understand the bug, the fix and the proof from this one commit.

## 5. Testing Confidence
**Which test gives you the most confidence in your project? Why?**

**Response:**
`test_scale_recipe_does_not_change_original` in `test_recipe_utils.py`. It scales the sample recipe to 8 servings, then checks that the original still has 4 servings and 2 cups of flour.

This is the bug that would be hardest to notice by hand. If the original were modified, the first scale would look correct, but every later view or scale of that recipe in the same session would use wrong numbers. Because ingredients are nested dictionaries, an ordinary shallow copy would cause exactly this bug, and this test guards against it. I trust it more than tests that just check a result, because it checks for a side effect.

## 6. Testing Curveball
**Your entire test suite passes, but a user reports that one of your features is broken. How could both things be true?**

**Response:**
Tests only check what they were written to check. This actually happened in my project. `test_main_random_meal` passed while option 6 was broken: it only asserted that "How about this one?" was printed. A stray `break` made the whole app quit right after the suggestion, and the test never looked at what happened next. The tests were green, but a user would have seen the app exit.

Other ways both can be true:
- **Different data.** My tests use small sample recipes, while users use the real `recipes.json`, which could have a missing field or a `servings` value of 0.
- **Simulated input.** The tests feed input with `monkeypatch`, so they never test a real terminal or Docker without `-it`.
- **Different environment.** CI runs Python 3.12 on Ubuntu, while I developed on Python 3.13 on Windows.

## 7. Regression
**Describe one bug, mistake, or unintended behavior that your tests caught during development. What test exposed it?**

**Response:**
When I added the scale feature, Exit moved from option 7 to option 8. My `app.py` still printed "Invalid option. Please choose 1-7." `test_main_menu_options` caught it: it enters an invalid option ("9") and asserts that the output contains "Please choose 1-8." The test failed and the output showed the old "1-7" message, so I fixed the line and folded the fix into the correct commit before pushing.

It's a small bug, but it's exactly the kind of inconsistency a person stops noticing after looking at the menu many times.

## 8. Docker
**What problem does your Docker setup solve that `requirements.txt` alone does not?**

**Response:**
`requirements.txt` only lists Python packages. It assumes the person already has the right Python version installed, knows how to make a virtual environment, and runs the right install commands on their own operating system.

The `Dockerfile` packages all of that together: the base image (`python:3.12-slim`, the same version CI uses), the install step, the project files and the start command. Anyone with Docker gets the same environment with two commands, `docker build` and `docker run -it`, whether they're on Windows, Mac or Linux.

This matters for my project: my coverage reports show I developed on Python 3.13 on Windows, while CI runs 3.12 on Ubuntu. Docker removes that kind of difference. It also runs the app as a non-root user and uses `.dockerignore` to keep caches, `.git` and `.env` out of the image, which `requirements.txt` can't do.

## 9. Docker Curveball
**Your project works correctly on your computer but fails inside Docker. What are two things you would investigate first, and why?**

**Response:**
1. **Whether the container was run interactively.** My app uses `input()`. Without `docker run -it`, there's no keyboard input attached, and the first `input()` raises `EOFError`. That's the most likely cause for an interactive CLI app, and it's quick to rule out.
2. **Whether the files the app needs are in the image at the expected paths.** `app.py` opens `config.json` and then `recipes.json` using relative paths, so they must be in `/app`, the `WORKDIR`. I would check that `.dockerignore` isn't excluding them, and that file names match in case. Windows ignores case in file names but Linux doesn't, so `Recipes.json` vs `recipes.json` would work on my machine and fail in the container. Running `docker run --rm recipe-planner ls -la` shows exactly what's inside.

## 10. Continuous Integration
**Explain what happens from the moment you push a commit to GitHub until your GitHub Actions workflow finishes.**

**Response:**
1. GitHub checks `.github/workflows/tests.yml` to see whether the event matches a trigger. My workflow runs on a push to `master` and on pull requests targeting `master`. A push to a feature branch with no open PR doesn't trigger it.
2. If it matches, GitHub starts a fresh `ubuntu-latest` virtual machine for the `test` job.
3. The job runs its steps in order:
   - `actions/checkout@v4` downloads the repository at that commit
   - `actions/setup-python@v5` installs Python 3.12
   - `pip install -r requirements.txt` installs pytest and the other dependencies
   - `pytest` runs the whole test suite
4. If every step exits successfully, the run is marked passed (green). If any step fails, for example a failing test, it's marked failed (red).
5. The result shows next to the commit and on the PR, so I can see before merging whether the change broke anything. Then the virtual machine is thrown away.

## 11. CI Curveball
**What does a green CI result prove about your project? What does it not prove?**

**Response:**
**It proves:**
- On a clean Ubuntu machine with Python 3.12, the dependencies in `requirements.txt` install correctly.
- Every test in the suite passes. So the project doesn't depend on something that only exists on my computer, and nothing the tests check has broken.

**It does not prove:**
- **That the app is correct.** It's only as good as the tests, and my random-meal bug passed CI before I fixed the test.
- **That the Docker image builds or runs.** My workflow never runs `docker build`.
- **That the code passes Ruff.** CI doesn't run it.
- **That it works on Windows, Mac or other Python versions.**
- **That the app is easy to use, or that the code is secure.**

## 12. AI-Assisted Development
**Describe one AI suggestion you accepted or adapted during the project. How did you verify that the suggestion was appropriate?**

**Response:**
I used Claude to help write the Scale Recipes by Servings feature: `scale_recipe()`, its tests and the menu option. I accepted the overall design (deep copy, multiply by `new_servings / original servings`, round to 2 decimals, `ValueError` for invalid servings) after verifying it:
- **Read the code** and asked about parts I didn't understand before committing.
- **Questioned the design.** I asked how a user could scale by ½ if only integers were allowed. I confirmed that the input is the target number of servings, not a multiplier, so entering 2 for a 4-serving recipe halves it, and there's a test for scaling down.
- **Ran the test suite** locally and in CI.
- **Ran the app myself** and scaled Chicken Alfredo from 4 to 2 servings to check that every quantity was halved.

When the tests failed on my machine (the "1-7" message), I traced it myself and found that my `app.py` hadn't been fully updated.

## 13. AI Judgment
**Describe one AI suggestion that you rejected, changed significantly, or would not trust without further verification. Why?**

**Response:**
The first version of `scale_recipe()` checked `isinstance(new_servings, bool) or not isinstance(new_servings, int)`. I asked why the `bool` check was needed. The answer was that in Python `bool` is a subclass of `int`, so `True` would be accepted as 1 serving. That's technically correct, but my menu always converts input with `int()`, so a boolean can never reach the function in practice. I decided the extra check made the code harder to read for no real benefit, so I removed it, along with the `True` test case.

I also wouldn't trust the AI's `Dockerfile` without testing it myself. The AI wasn't able to build or run the image, so I built it, ran the app with `docker run -it` and ran the tests inside the container before merging.

## 14. Security & Privacy
**Identify one security or privacy risk you checked for in your project. What did you do to reduce that risk?**

**Response:**
**Risk:** secrets committed to the repository. Once something is pushed to a public GitHub repo it stays in the history even if you delete the file later.

**What I checked:** I searched the full git history on every branch for API keys, tokens, passwords and private keys, and found none. `config.json` contains only app settings.

**What I did to reduce the risk:**
- **Added `.env` and `.env.*` to `.gitignore`** (PR for #19) so secret files can't be committed by accident in the future.
- **Excluded `.env` in `.dockerignore`** so secrets wouldn't be copied into the Docker image either.
- **Made the container run as a non-root user** (`appuser`) to limit damage if something went wrong inside it.

I also noticed a privacy issue: some of my commits show my `@cmich.edu` email in their metadata, which is public on GitHub. I decided not to rewrite history for a school project. Going forward I could set Git to use my GitHub `noreply` address.

## 15. Professional Handoff
**Imagine another developer clones your repository tomorrow and you are unavailable to help them. What parts of your repository would help them understand, run, test, and continue the project?**

**Response:**
- **`README.md`** explains:
  - what the app does
  - the project structure (what each file is for)
  - requirements
  - setup steps for Windows and macOS/Linux
  - how to run the app
  - what each setting in `config.json` does
  - how to run the tests and coverage
  - how to build and run it with Docker
- **`requirements.txt` and the `Dockerfile`** give two ways to get a working environment.
- **The tests** in `test_recipe_utils.py` and `test_app.py` show how each function is supposed to behave, including edge cases, and tell a new developer right away if they break something.
- **The GitHub Actions workflow** checks their pull requests automatically.
- **Issues and pull requests** (#3, #13, #15, #17, #19) document why each change was made.
- **`TOOLS.md` and `pyproject.toml`** explain how I used Ruff and pytest-cov.

## 16. Final Self-Assessment
**What part of the project are you most proud of? If you had one additional week, what would you improve first and why?**

**Response:**
**Most proud of:** I really liked how systematic my development process was. Every feature and fix went through an Issue, a branch, a PR and a CI check, and I caught real bugs along the way, like the random meal option exiting the app.

**First improvement:** I would refactor the menu in `app.py` from a long `if/elif` chain to a dictionary that maps each choice to a function. I first wrote about this in my Checkpoint 1 reflection, and adding the scale feature proved the point: adding option 7 forced me to renumber Exit and update several existing tests and messages. With a dictionary, adding a feature would mean adding one entry, and the valid range in the error message could be generated automatically.

I'd also add Ruff and a `docker build` step to the CI workflow, so a green result proves more than it does now.