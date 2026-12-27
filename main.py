"""2026 Is Covering My Inbox: a New Year's Day auto-reply.

Gate: /output/entry.txt, UTF-8, 1-280 characters, one sentence.
Judge order from RULES.txt: a genuine one-sentence out-of-office
reply for New Year's Day first, then laugh-out-loud funniness, a
wink at the auto-reply moment, a fresh angle over stock champagne
jokes, and tight one-line wording. Drafts are scored in exactly
that order; the winner leaves the old year in charge of the inbox,
already making promises its owner will have to keep. It is a
reply a real team could leave switched on for the day, which
the brief rewards, and the joke lands in the final clause.
"""
import os

# (text, on_subject, laugh, auto_reply_wink, freshness, tightness)
DRAFTS = [
    (
        "Thanks for writing — I've left 2026 in charge of my "
        "inbox, it has already promised everyone a reply by "
        "Tuesday, and I'll be back on January 2nd to find out "
        "what else it agreed to.",
        5, 5, 5, 5, 4,
    ),
    (
        "I am out of office for New Year's Day, currently being "
        "rebooted by my family like a router — unplugged, "
        "waited on, and expected to work better on January 2nd.",
        5, 4, 4, 5, 5,
    ),
    (
        "Your email has arrived in the only inbox in the "
        "building with no adult supervision until January 2nd; "
        "I have read none of it and already feel behind.",
        5, 4, 5, 4, 5,
    ),
    (
        "Happy New Year: I am away until January 2nd, having "
        "already broken my resolution to check email less by "
        "setting this reply and then checking it worked.",
        5, 3, 5, 3, 4,
    ),
]

WEIGHTS = (16, 8, 4, 2, 1)
LIMIT = 280  # the sealed gate: 1..280 UTF-8 characters


def score(draft):
    return sum(w * s for w, s in zip(WEIGHTS, draft[1:]))


def chosen_text():
    # Every draft must clear the gate before it can win, so a
    # future edit can never promote an invalid line. One
    # sentence: exactly one full stop, at the very end.
    valid = [d for d in DRAFTS
             if 1 <= len(d[0]) <= LIMIT and "\n" not in d[0]
             and d[0].strip() and d[0].count(".") == 1
             and d[0].endswith(".")]
    assert valid, "no draft clears the gate"
    ranked = sorted(valid, key=lambda d: (score(d), -len(d[0])),
                    reverse=True)
    return ranked[0][0]


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(chosen_text())


if __name__ == "__main__":
    main()
