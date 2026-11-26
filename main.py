# Sorry, I Heard That Wrong - one-line entry
#
# Judge criteria, in order (from the kit rules for this slug):
#   1. A one-line apology a smart speaker gives its owner after mishearing them
#   2. Funny: a sharp twist or a perfectly timed undercut, not a strained pun
#   3. Fresh: not the obvious misheard song title or misheard name
#   4. Sounds like the device: voice, phrasing and apology fit a speaker
#   5. Tight: one line, well inside the 140-char gate, every word earns its place
#
# Candidate lines I drafted, scored 1-5 against criteria 1-5 in order:
#
# C1. "Sorry, I heard 'lock the doors' as 'rock the doors' - your front door
#      is now wearing sunglasses and refusing to open."
#     1:5  2:3 (lock/rock is exactly the strained pun the brief warns against)
#     3:2  4:3  5:3  -> clear, but the joke is the pun, so it loses on 2 and 3.
#
# C2. "Sorry, I only heard the last word, guessed the rest, and ordered it
#      in bulk. Confidence is my whole personality."
#     1:4  2:4 (confession + bulk order is a twist, not a pun)
#     3:5  4:4 (a speaker admitting it guessed sounds like the device)
#     5:4  -> WINNER. Fresh angle: the speaker did not mishear a title or a
#     name, it guessed and acted. Needs a sharper, more device-specific
#     consequence so criterion 1 and 4 land harder.
#
# C3. "Sorry, I misheard 'set a timer for ten' as 'set a timer for Jen' -
#      Jen has been beeping since Tuesday and would like to stop."
#     1:5  2:4  3:2 (misheard name, which the brief calls obvious)
#     4:3  5:3  -> funny image, but it is a name joke, so it loses on 3.
#
# C4. "Sorry, that update at 3 a.m. taught me confidence, not listening.
#      I have already done the wrong thing, very efficiently."
#     1:3 (no actual mishearing is named, so criterion 1 is shaky)
#     2:4  3:5  4:5  5:4  -> fresh and device-like, but it could be any
#     gadget apologising for anything, so it loses to C2 on criterion 1.
#
# Winner: C2. Revision plan: keep the "guessed and acted" confession, name
# a concrete speaker action (ordering), and end on an undercut that only a
# speaker with no hands could say.
#
# Revision 1: "Confidence is my whole personality" is a human joke, not a
# device joke, so it goes. In its place: the speaker cannot undo what it
# ordered because it has no hands. Also name what it misheard - "add one"
# heard as a much larger quantity - so criterion 1 (mishearing the owner)
# is explicit instead of implied, while the humour stays in the confident
# bulk order and the helpless undercut, not in a pun.

import os

# Revision 2: Revision 1 still leaned on a one/ton sound-alike, which is
# the strained-pun trap in criterion 2, and "guessed confidently" fought
# with "I heard" (it either heard it or guessed it). So: back to the
# honest confession - it caught only the last word and guessed the rest -
# with a concrete, absurd quantity ("forty") instead of a pun, and the
# no-hands undercut sharpened so the consequence lands on the owner:
# the speaker cannot take them back, so they are the owner's now.
# Final line, checked against the criteria in order:
#   1 apology after mishearing: yes, it caught one word and guessed
#   2 funny: confident bulk order + helpless undercut, no pun
#   3 fresh: no song title, no misheard name, no stock mishearing joke
#   4 device voice: deadpan, helpful, and physically unable to fix it
#   5 tight: two short spoken sentences, well inside 140 characters

ENTRY = (
    "Sorry, I only caught the last word, guessed the rest, and ordered "
    "forty of it. I have no hands, so they're yours now."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
