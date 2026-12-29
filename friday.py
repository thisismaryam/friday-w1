"""FRIDAY v0: greets you by name and keeps your to-do list while it runs.

Start FRIDAY:    python friday.py      (on a Mac or Linux: python3 friday.py)
Run the tests:   python -m pytest      (python3 -m pytest)

Fill in the TODOs, one at a time, and run the tests after each one: a red test names
the TODO it is waiting for. Each TODO says which Week 1 lesson teaches it.
Until TODO 7 is done, typing quit does not stop FRIDAY: press Ctrl+C instead.
"""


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

    # TODO 1, add (deck 5, lists): when command is add, put rest on the end of the list
    #   with tasks.append(rest), then return a reply that names the task, like: Added: buy milk
    #
    # TODO 2, list (deck 5, elif and for loops): use elif for the next command. Return every task
    #   on its own line, numbered from 1, like: 1. buy milk
    #   Keep a counter that starts at 0 and goes up by 1 each time round, like the running
    #   total in deck 5. str(n) turns the number into text so you can glue it on with +,
    #   and "\n" starts a new line. When the list is empty, say so instead.
    #
    # TODO 3, done (deck 5, elif; deck 4, changing a type): rest holds a number as text, like "2".
    #   int(rest) turns it into the whole number 2. People count tasks from 1, but Python counts list
    #   places from 0, so task number n sits at place n - 1, and tasks.pop(n - 1) takes it off the list.
    #   Example: with tasks = ["milk", "eggs"], done 2 runs tasks.pop(1), which removes "eggs".
    #   A number that is not on the list (0, or bigger than len(tasks)) gets a polite answer, never a crash.
    #
    # TODO 4, anything else (deck 5, else): FRIDAY is literal. Return a reply that repeats
    #   the command you typed, and names the commands it does know.
    return "TODO: FRIDAY can't do this yet."


def main():
    # TODO 5 (deck 4, variables, and deck 5, input): ask for the user's name with input(),
    #   and keep the answer in the box called name.
    name = "friend"
    # TODO 6 (deck 4, gluing strings): greet them by name, like: Hello, Sam. I'm FRIDAY.
    tasks = []
    while True:  # deck 5: a while loop repeats its indented lines until a break
        line = input("> ").strip()  # strip() drops spaces at the start and the end
        # TODO 7 (deck 5, break): when line is quit, say goodbye and break out of the loop.
        print(handle(tasks, line))


# Python runs main() only when you start this file with python friday.py,
# never when the tests import handle() from it.
if __name__ == "__main__":
    main()
