"""FRIDAY's chat (Week 2): sends your words to a free model, and remembers the conversation while FRIDAY runs.

Put this file next to friday.py, and test_chat.py in your tests folder. Then:

1. Fill in the TODOs below, one at a time, and run python -m pytest after each one (python3 on a Mac
   or Linux). A red test names the TODO it is waiting for. The tests use pretend models, so they
   need no key and no internet.
2. Add the chat command to friday.py: the two steps at the bottom of this file.
3. Choose a free model and set FRIDAY_URL, FRIDAY_MODEL and, for a cloud model, FRIDAY_API_KEY in
   your terminal. Then start FRIDAY and type: chat hello. The project page links a guide for this.

Each TODO says which Week 2 lesson teaches it.
"""
import json
import os
import urllib.error
import urllib.request

HISTORY = []  # every message so far, yours and the model's: the model remembers nothing between calls (deck 5)


def user_message(text):
    return {"role": "user", "content": text}


def assistant_message(text):
    return {"role": "assistant", "content": text}


def make_request(history):
    """The request a model's API expects (deck 4): the model's name, and every message so far."""
    return {"model": os.environ.get("FRIDAY_MODEL", "a-free-model"), "messages": history}


def answer_text(reply):
    """The text inside a reply (deck 3): choices, item 0, message, content."""
    return reply["choices"][0]["message"]["content"]


def send_to_model(request):
    """Sends one request to the real model and returns its reply as a dictionary (deck 4, Your first real call).

    Nothing to fill in here. The address, the model and the key come from environment variables (deck 3),
    so no key is ever in your code. If the model can't be reached, or answers with an error code such as
    401 or 429, urlopen raises urllib.error.URLError, and chat_turn() catches it (TODO 4).
    """
    req = urllib.request.Request(
        os.environ.get("FRIDAY_URL", "http://localhost:11434/v1/chat/completions"),
        data=json.dumps(request).encode(),
        headers={"Content-Type": "application/json",
                 "Authorization": "Bearer " + os.environ.get("FRIDAY_API_KEY", "none")},
    )
    with urllib.request.urlopen(req, timeout=60) as response:
        return json.loads(response.read())


def chat_turn(history, text, send):
    """One turn of the chat, and FRIDAY's answer as text.

    send is the function that talks to the model: send_to_model at home, a pretend one in the tests
    (deck 5, A pretend model for tests). That is why it is an input here.
    """
    history.append(user_message(text))
    try:
        reply = send(make_request(history))
    except urllib.error.URLError as error:
        history.pop()
        return "FRIDAY couldn't reach the model: " + str(error)
    answer = answer_text(reply)
    history.append(assistant_message(answer))
    return answer


def ask(text):
    """What friday.py's chat command calls: one turn with the real model, using HISTORY above."""
    return chat_turn(HISTORY, text, send_to_model)


# Then add the chat command to friday.py (Week 1 deck 5, elif):
#
#   1. At the very top of friday.py, write:   from chat import ask
#      It borrows ask() from chat.py, the file next to friday.py. Week 3 explains import fully.
#
#   2. In handle(), next to your other commands, add:
#          elif command == "chat":
#              return ask(rest)
#
# tests/test_chat.py checks both steps: its last test types "chat hello" into handle().
