# NOTES

Draft notes for Week 2 — replace the placeholders below with your own experience once you test FRIDAY with a free model.

## What FRIDAY does today

FRIDAY runs in the terminal, greets you by name, and manages an in-memory to-do list (`add`, `list`, `done`, `quit`). With Week 2 added, it also supports `chat <message>`, sending the full conversation history to a model endpoint configured via environment variables (`FRIDAY_URL`, `FRIDAY_MODEL`, `FRIDAY_API_KEY`) and returning a clear message instead of crashing if the request fails.

## Plan and diagram changes

- Week 1 started with the terminal to-do list, `PLAN.md`, `README.md`, and `diagram.png`.
- Week 2 adds `chat.py`, `tests/test_chat.py`, and the `chat` command inside `friday.py`.
- (Add anything else that changed from your original plan or drawing.)

## One bug I hit

- (Describe one real bug you ran into, how you found it, and how you fixed it.)

## Which free model I used and why

- (Not yet connected to a live model — tests currently use the pretend model in `tests/test_chat.py`. Update this with the free model you choose and why.)

## What FRIDAY should learn next

- (Write what you want to add next, such as saving tasks to a file or improving chat memory.)
