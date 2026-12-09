#!/usr/bin/env python3
"""Friday 5 PM Hotfix — make.fun one-liner entry.

Competition: u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1
Writes the chosen commit message to /output/entry.txt (no trailing newline).

Candidates, scored 1-5 on the judge's five criteria in order:
  (1) a one-line git commit message for a Friday 5 PM production hotfix,
      clearly about that hotfix, not a slogan or a note about something else
  (2) sharpness: fewest hard words; a tired engineer glancing at the log
      at 5 PM on a Friday knows what broke and that it is fixed
  (3) plausibility in a real shared history: could sit in a repo log
      without embarrassment, follows commit subject conventions
  (4) wit drawn from the situation itself — the late hour, the panic,
      the broken deploy — rather than a pun bolted on
  (5) restraint: no filler, no ticket noise, no explaining,
      no exclamation marks doing the work of precision

1. (81) "Fix Friday deploy that took down checkout; rolled back before
   the weekend noticed."
   5 / 4 / 4 / 4 / 4 = 21
   Names the deploy, the break and the rollback, and the weekend line
   carries the hour well, but it spends words getting there.

2. (76) "Fix the 5 PM deploy that broke login; prod is back before the
   weekend starts."
   5 / 4 / 4 / 3 / 4 = 20
   Clear and plausible, but "before the weekend starts" is flat —
   it states the hour instead of using it.

3. (76) "Revert Friday's deploy: it broke payments, now fixed before
   anyone's weekend."
   5 / 4 / 3 / 3 / 3 = 18
   The colon plus "now fixed" reads clunky, and "anyone's weekend"
   tries too hard to be cute.

4. (74) "Fix hotfix: Friday deploy broke checkout, restored in time for
   the weekend."
   4 / 4 / 3 / 3 / 4 = 18
   "Fix hotfix" is redundant, "restored in time" is vague about what
   was restored, and the comma join is loose for a subject line.

5. (74) "Undo Friday 5 PM deploy that killed checkout; prod restored,
   weekend saved."
   5 / 4 / 4 / 4 / 4 = 21
   "Weekend saved" is the punchiest turn of the bunch, but the line
   runs a beat longer than it needs to.

6. (61) "Fix broken Friday deploy; checkout back up before the weekend."
   4 / 4 / 5 / 3 / 5 = 21
   The tightest and cleanest log line here, but "broken deploy" never
   says what actually broke — the reader has to guess it was checkout.

7. (62) "Hotfix the Friday deploy that took down checkout; prod is back."
   5 / 5 / 4 / 3 / 5 = 22
   Names the break and the fix in few words, but "Hotfix the..." is a
   less standard subject opener than "Fix...".

8. (60) "Fix Friday 5 PM deploy that took down checkout; prod is back."
   5 / 5 / 5 / 4 / 5 = 24
   Selected: the hour is in the line itself, the deploy is named, the
   break is checkout, the fix is "prod is back", imperative "Fix"
   opens it like a real subject line, and "took down" carries the
   panic without any joke bolted on.
"""

import os

ENTRY = "Fix Friday 5 PM deploy that took down checkout; prod is back"

# Imperative verbs a commit subject may open with.
IMPERATIVE_VERBS = ("fix", "revert", "undo", "hotfix")

# Words naming what broke in a production hotfix.
BREAK_WORDS = ("checkout", "login", "payments", "sign-in", "signin")

# Words signalling the break is fixed.
FIX_WORDS = ("back", "fixed", "restored", "revert", "rolled back")


def check_length(text: str) -> None:
    """Gate: 1 to 100 characters."""
    assert 1 <= len(text) <= 100, f"length {len(text)} out of 1-100"


def check_single_line(text: str) -> None:
    """Gate: exactly one line, no line breaks."""
    assert "\n" not in text and "\r" not in text, "must be a single line"


def check_no_double_spaces(text: str) -> None:
    """Gate: no double spaces, no edge whitespace."""
    assert text == text.strip(), "leading/trailing whitespace"
    assert "  " not in text, "double space"


def check_no_exclamation(text: str) -> None:
    """Gate: no exclamation marks — precision does the work."""
    assert "!" not in text, "exclamation mark present"


def check_names_break_and_fix(text: str) -> None:
    """Gate: names the Friday hotfix, what broke, and that it is fixed."""
    lowered = text.lower()
    assert "friday" in lowered, "must name the Friday hotfix"
    assert any(word in lowered for word in BREAK_WORDS), \
        "must name what broke"
    assert any(word in lowered for word in FIX_WORDS), \
        "must say it is fixed"


def check_commit_subject_style(text: str) -> None:
    """Gate: reads like a real commit subject — imperative opener,
    no trailing period."""
    assert not text.endswith("."), "commit subject has no trailing period"
    first_word = text.split(" ", 1)[0].lower()
    assert first_word in IMPERATIVE_VERBS, \
        f"subject must open with an imperative verb, got {first_word!r}"


def check_no_ticket_noise(text: str) -> None:
    """Gate: no ticket references, issue numbers, or link noise —
    a commit subject stands on its own words, and a reader should
    not need a tracker to understand what happened."""
    lowered = text.lower()
    assert "ticket" not in lowered, "ticket reference present"
    assert "see also" not in lowered, "cross-reference noise present"
    assert "http://" not in lowered, "URL present"
    assert "https://" not in lowered, "URL present"
    assert "www." not in lowered, "URL present"
    for index, char in enumerate(text):
        if char == "#" and index + 1 < len(text) and text[index + 1].isdigit():
            raise AssertionError("issue-number reference present")
    for word in text.split():
        stripped = word.strip(".,;:()[]\"'")
        parts = stripped.split("-")
        if (
            len(parts) == 2
            and parts[0].isalpha()
            and parts[0].isupper()
            and parts[1].isdigit()
        ):
            raise AssertionError(f"ticket key present: {word!r}")


def check_imperative_opening(text: str) -> None:
    """Gate: the subject opens with a capitalised imperative verb,
    followed straight by content. Unlike the verb-membership check,
    this also enforces the surface conventions of a real log line:
    the opener is capitalised, it is a single word, it is not
    padded with an article, and the line carries at least two
    more words after the verb."""
    words = text.split(" ")
    opener = words[0]
    assert opener[:1].isupper(), "subject opener must be capitalised"
    assert "-" not in opener, "opener must be a single word"
    assert len(words) >= 3, "subject needs content after the verb"
    assert words[1].lower() not in ("the", "a", "an"), \
        "no article padding after the imperative verb"


def check_names_time(text: str) -> None:
    """Gate: the Friday 5 PM hour itself must be named, and named
    early — the brief is a Friday 5 PM hotfix, not just any Friday
    deploy, so "weekend" alone does not count and the hour must
    frame the break rather than trail after it."""
    lowered = text.lower()
    hour_markers = ("5 pm", "5pm", "5:00", "evening", "late friday")
    found = [marker for marker in hour_markers if marker in lowered]
    assert found, "must name the late hour (5 PM or evening)"
    assert "friday" in lowered, "must name Friday with the hour"
    hour_at = min(lowered.find(marker) for marker in found)
    break_at = min(
        (lowered.find(word) for word in BREAK_WORDS if word in lowered),
        default=len(text),
    )
    assert hour_at < break_at, "the hour must frame the break, not trail it"


def validate(text: str) -> None:
    check_length(text)
    check_single_line(text)
    check_no_double_spaces(text)
    check_no_exclamation(text)
    check_no_ticket_noise(text)
    check_names_break_and_fix(text)
    check_commit_subject_style(text)
    check_imperative_opening(text)
    check_names_time(text)


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
