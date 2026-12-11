"""Write a short letter to a friend after their first crypto mistake.

Gate: UTF-8 text of 1 to 700 characters at /output/entry.txt. The judge
compares letters in pairs: warmth, one honest lesson, encouragement, and
plain-spoken relatability beat cleverness.
"""

import os

LETTER = (
    "Hey — I know that hollow, slightly sick feeling, refreshing a balance "
    "that isn't coming back. I've stood exactly there. You didn't lose that "
    "money because you're foolish; you learned, expensively, that urgency "
    "is where mistakes hide. Next time, write down your reason, sleep on "
    "it, and size it so being wrong is survivable. That's the whole lesson. "
    "You're still here and still curious, and that matters more than one "
    "bad trade. Someday we'll laugh about this tuition — just not tonight. "
    "Tonight, close the app, drink some water, and eat something warm. "
    "I'm in your corner for the next, slower decision."
)


def main():
    assert 1 <= len(LETTER) <= 700, len(LETTER)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
