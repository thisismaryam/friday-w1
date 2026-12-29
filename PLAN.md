# PLAN

## Problem

Keeping track of everyday tasks while working in the terminal is annoying when you have to switch to a separate app or clunky tool just to jot down a quick reminder.

## Who FRIDAY is for

FRIDAY is for students, developers, and anyone who spends time in the terminal and wants a simple, lightweight personal assistant they can run locally and build up step by step.

## Goals

1. **Working terminal to-do assistant**
   Greet the user by name and support `add`, `list`, `done`, `quit`, and unknown commands politely without crashing.
   - **Done:** A user can run `python friday.py` to manage tasks in memory and exit cleanly, and `python -m pytest` passes all tests in `tests/test_todo.py`.

2. **Automated tests and secret checks on every push**
   Catch broken behavior and accidental API keys early using GitHub Actions.
   - **Done:** `.github/workflows/tests.yml` runs on GitHub and shows a green check on the latest commit on `main`.

3. **Clear, stranger-friendly documentation**
   Explain what FRIDAY does, who it is for, and how to start and test it without needing extra context, ready for adding AI chat in Week 2.
   - **Done:** `PLAN.md` and an updated `README.md` (with the placeholder note removed) are committed and pushed to the public GitHub repo.
