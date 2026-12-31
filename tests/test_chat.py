"""FRIDAY's chat tests. Run them from the folder that holds friday.py and chat.py:

    python -m pytest

Every test hands chat_turn() a pretend model instead of the real one (deck 5, A pretend model for tests),
so they need no key and no internet: GitHub runs them with the network switched off. They fail until you
fill in the TODOs in chat.py, and each message names the TODO to look at.
"""
import urllib.error

import chat
from chat import chat_turn

ANSWER = "Hello from the pretend model."


def fake_send(request):
    """A pretend model: it always gives the same answer, and never touches the network."""
    return {"choices": [{"message": {"role": "assistant", "content": ANSWER}}]}


def test_one_turn_returns_the_answer_and_keeps_both_messages():
    history = []
    reply = chat_turn(history, "Hi, I'm Sam.", fake_send)
    assert reply == ANSWER, f"TODO 5 in chat.py: chat_turn should return the model's answer, {ANSWER!r}, but it returned {reply!r}."
    want = [{"role": "user", "content": "Hi, I'm Sam."}, {"role": "assistant", "content": ANSWER}]
    assert history == want, f"TODOs 1, 2, 3 and 5 in chat.py: after one turn the history should be {want}, but it is {history}."


def test_the_whole_history_is_sent_every_turn():
    sent = []

    def counting_send(request):
        sent.append(len(request["messages"]))
        return fake_send(request)

    history = []
    chat_turn(history, "My name is Sam.", counting_send)
    chat_turn(history, "What is my name?", counting_send)
    assert sent == [1, 3], (
        f"TODO 3 in chat.py: the model remembers nothing, so turn 2 must send all 3 messages so far "
        f"(yours, its answer, yours again). The pretend model was sent {sent} messages.")


def test_a_failed_request_gives_a_clear_message_not_a_crash():
    def broken_send(request):
        raise urllib.error.URLError("no network")

    history = []
    try:
        reply = chat_turn(history, "Hello?", broken_send)
    except urllib.error.URLError:
        raise AssertionError("TODO 4 in chat.py: a failed request crashed FRIDAY. Send it inside try: and catch urllib.error.URLError.") from None
    assert isinstance(reply, str) and "no network" in reply, f"TODO 4: the reply should say what went wrong (here: no network), but it was {reply!r}."
    assert history == [], f"TODO 4: after a failed turn, history.pop() takes your unanswered message off, but the history is {history}."


def test_an_error_code_is_caught_too():
    def refusing_send(request):
        raise urllib.error.HTTPError("http://model.example", 429, "Too Many Requests", {}, None)

    try:
        reply = chat_turn([], "Hello?", refusing_send)
    except urllib.error.URLError:
        raise AssertionError("TODO 4 in chat.py: a 429 answer crashed FRIDAY. An HTTPError is a kind of URLError, so the same except catches it.") from None
    assert "429" in reply, f"TODO 4: the reply should include the reason (HTTP Error 429: Too Many Requests), but it was {reply!r}."


def test_friday_has_a_chat_command(monkeypatch):
    from friday import handle
    monkeypatch.setattr(chat, "send_to_model", fake_send)  # no real call: ask() uses the pretend model
    monkeypatch.setattr(chat, "HISTORY", [])
    tasks = ["buy milk"]
    reply = handle(tasks, "chat hello")
    assert reply == ANSWER, (
        f"friday.py: handle() should answer 'chat hello' with ask(rest), but it replied {reply!r}. "
        "Add the two steps at the bottom of chat.py.")
    assert tasks == ["buy milk"], f"friday.py: chat should leave the to-do list alone, but the list is now {tasks}."
