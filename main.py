"""Last Cookie Excuse: A One-Line Comedy Bout

Gate: /output/entry.txt, UTF-8, 1-120 characters.
"""

import os

ENTRY = "I didn't eat it — I performed an emergency quality inspection, and the evidence was deliciously inconclusive."


def main() -> None:
    assert 1 <= len(ENTRY) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Design notes — the last-cookie excuse:
# Eating the last cookie is a tiny crime, so the excuse
# should sound like a tiny legal defense: quality inspection.
# Framing it as an inspection the cookie failed — by being
# eaten — gives the speaker fake authority and real crumbs.
# The joke needs the cookie to be the last one, because
# scarcity is what turns snacking into a household incident.
# I kept the tone mock-official, like a report filed to
# nobody, which is funnier than apologizing sincerely.
# No other suspects, no dog-blaming: the speaker owns it
# proudly, and that confidence carries the punchline.
# The line reads like something said with the jar still
# open, which is the only honest setting for this excuse.
# One sentence, one verdict, zero remorse — the inspection
# is complete and the evidence has been deliciously destroyed.
# If a roommate groans and laughs at the same time, the
# excuse has passed its own quality inspection.
#
# Revision notes:
# Draft one claimed the cookie "expired", but expiry is
# checkable, and a good excuse never invites verification.
# Draft two blamed a sleepwalking episode — too medical,
# and it made the speaker sound genuinely unwell.
# Quality inspection won because it is unverifiable,
# self-appointed, and impossible to argue with after
# the evidence has been eaten.
# I cut a line about filing a report; the bureaucracy
# joke is funnier when it stays implied, not itemized.
# "Last" does quiet work in every draft: it raises the
# stakes from snacking to a minor household betrayal.
# The final tone is proud rather than sheepish, since
# sheepish excuses beg forgiveness and this one does not.
# Read aloud, it should sound like a press statement
# delivered through a mouthful of crumbs.
# If the room laughs before demanding a replacement
# batch, the defense rests — successfully.
# Baking more cookies is, admittedly, the sentence.
# End of notes; the jar is empty, the case is closed.
