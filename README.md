# FRIDAY

FRIDAY is a lightweight personal assistant that runs right in your terminal. It greets you by name and lets you add, view, and check off tasks during a session without needing an account, browser, or extra setup. It is built for students, developers, and anyone who works in the terminal and wants a simple, ownable assistant they can run locally and grow over time.

## Start FRIDAY

You need Python 3.12 or newer. In a terminal, in this folder:

```
python friday.py
```

On a Mac or Linux, type `python3` if `python` is not found.

What FRIDAY understands:

- `add <task>` puts a task on the list
- `list` shows every task, numbered from 1
- `done <number>` takes that task off the list
- `quit` stops FRIDAY

FRIDAY keeps the list in memory, so it is empty again each time you start it.

## Run the tests

```
python -m pip install -r requirements.txt
python -m pytest
```

The tests are in `tests/`. GitHub runs them too, on every push, with `.github/workflows/tests.yml`.

## Next

Week 2: FRIDAY learns to chat with a free AI model. When it does, say here which model it uses and how to set the key.
