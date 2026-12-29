"""FRIDAY's to-do tests. Run them from the folder that holds friday.py:

    python -m pytest

Each test calls handle() the way main() does, then checks the reply and the list with assert.
They fail until you fill in the TODOs in friday.py, and each message names the TODO to look at.
Add your own tests too: a bug you find is a test you can write.
"""
from friday import handle


def reply_to(tasks, line):
    reply = handle(tasks, line)
    assert isinstance(reply, str), f"handle() should return FRIDAY's reply as text, but it returned {reply!r}. Check every branch ends with return."
    return reply


def test_add_puts_the_task_on_the_list():
    tasks = []
    reply = reply_to(tasks, "add buy milk")
    assert tasks == ["buy milk"], f"TODO 1 in friday.py: after 'add buy milk' the list should be ['buy milk'], but it is {tasks}."
    assert "buy milk" in reply, f"TODO 1: the reply to add should name the task, but it was {reply!r}."


def test_list_numbers_every_task_from_1():
    tasks = ["buy milk", "call mum"]
    reply = reply_to(tasks, "list")
    assert "1. buy milk" in reply and "2. call mum" in reply, f"TODO 2 in friday.py: list should show '1. buy milk' and '2. call mum', but it showed {reply!r}."
    assert tasks == ["buy milk", "call mum"], f"TODO 2: list should only show the tasks, never change them, but the list is now {tasks}."


def test_done_takes_that_task_off_the_list():
    tasks = ["buy milk", "call mum"]
    reply_to(tasks, "done 1")
    assert tasks == ["call mum"], f"TODO 3 in friday.py: after 'done 1' only 'call mum' should be left, but the list is {tasks}. Task 1 is tasks[0]."


def test_done_with_a_number_not_on_the_list_is_polite():
    tasks = ["buy milk"]
    reply = reply_to(tasks, "done 7")
    assert tasks == ["buy milk"], f"TODO 3: 'done 7' with one task should change nothing, but the list is {tasks}."
    assert "7" in reply, f"TODO 3: the reply to 'done 7' should say there is no task 7, but it was {reply!r}."


def test_unknown_command_gets_a_literal_answer():
    tasks = ["buy milk"]
    reply = reply_to(tasks, "dance")
    assert "dance" in reply, f"TODO 4 in friday.py: the reply to an unknown command should repeat it (dance), but it was {reply!r}."
    assert tasks == ["buy milk"], f"TODO 4: an unknown command should leave the list alone, but the list is {tasks}."
