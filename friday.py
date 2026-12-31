"""FRIDAY v0: greets you by name and keeps your to-do list while it runs.

Start FRIDAY:    python friday.py      (on a Mac or Linux: python3 friday.py)
Run the tests:   python -m pytest      (python3 -m pytest)

Fill in the TODOs, one at a time, and run the tests after each one: a red test names
the TODO it is waiting for. Each TODO says which Week 1 lesson teaches it.
Until TODO 7 is done, typing quit does not stop FRIDAY: press Ctrl+C instead.
"""
from chat import ask


def handle(tasks, line):
    """Runs one command on the list called tasks, and returns FRIDAY's reply as a string.

    line is what you typed, for example: add buy milk, or list, or done 1.
    The tests in tests/test_todo.py call this function directly, so nobody has to type.
    """
    parts = line.split(maxsplit=1)  # one cut, at the first space: the command word, then the rest
    if len(parts) == 0:
        return "Say a command: add, list, done or quit."
    command = parts[0]
    rest = parts[1] if len(parts) > 1 else ""  # the rest of the line, or empty text when there is none

    if command == "add":
        if rest == "":
            return "Add what? Example: add buy milk"
        tasks.append(rest)
        return "Added: " + rest
    elif command == "list":
        if len(tasks) == 0:
            return "Your list is empty."
        lines = []
        number = 0
        for task in tasks:
            number = number + 1
            lines.append(str(number) + ". " + task)
        return "\n".join(lines)
    elif command == "done":
        if not rest.isdecimal():
            return "Give a task number. Example: done 1"
        n = int(rest)
        if n < 1 or n > len(tasks):
            return "There is no task " + rest + "."
        task = tasks.pop(n - 1)
        return "Done: " + task
    elif command == "chat":
        return ask(rest)
    else:
        return "I don't know '" + line + "'. I know: add, list, done, chat, quit."


def main():
    name = input("What is your name? ").strip()
    print("Hello, " + name + ". I'm FRIDAY.")
    tasks = []
    while True:
        line = input("> ").strip()
        if line == "quit":
            print("Goodbye, " + name + ".")
            break
        print(handle(tasks, line))


# Python runs main() only when you start this file with python friday.py,
# never when the tests import handle() from it.
if __name__ == "__main__":
    main()
