import os

POEM = """Eleven seconds.
That's the voice note I recorded for you
on the platform, the day the train took you away —
"I'll call you when I land, I promise" —
and then I never landed anywhere that mattered,
and the promise rotted in my outbox.
Eleven seconds of my voice, saying your name
like it was a place I could still go back to.
I play it sometimes, on the train home,
and for eleven seconds, the world is small again,
and you are still the person I call first.
Then it ends. Then the silence starts.
Then I record it all over again.
"""


def resolve_out():
    candidates = []
    env = os.environ.get("ENTRY_OUT")
    if env:
        candidates.append(env)
    candidates.append("/output/entry.txt")
    candidates.append("./entry.txt")
    for path in candidates:
        parent = os.path.dirname(path)
        try:
            if parent:
                os.makedirs(parent, exist_ok=True)
            return path
        except OSError:
            continue
    return "./entry.txt"


def main():
    if not POEM.strip():
        raise ValueError("poem is empty; refusing to write an empty entry")
    out = resolve_out()
    data = POEM.encode("utf-8")
    with open(out, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
