# Idea: The Funniest Excuse You Overslept With

Gate: `entry.txt` must be UTF-8 text of 1–120 characters, not only white space.

Judge criteria, most important first:

1. Works as an excuse for oversleeping — a reason for sleeping in or failing to wake.
2. The comic turn is fresh: a reason not heard before, or a familiar one twisted somewhere new.
3. Lands in a single reading; setup and punch inside the one line.
4. Specific, concrete detail carries the joke, not vague groaning about alarms and Mondays.
5. Tight, rhythmic wording; every word earns its place.

## Candidates (character counts exclude the trailing newline)

| # | Chars | Line |
|---|------:|------|
| 1 | 99 | Sorry I overslept — my dream ran long, and I stayed through the credits for the post-credits scene. |
| 2 | 118 | Sorry, I overslept — my alarm went off, I negotiated a five-minute treaty, and my blanket ratified it for three hours. |
| 3 | 97 | I overslept because my dream had a loading screen and I refused to wake up before the boss fight. |
| 4 | 99 | Sorry I overslept; my cat slept on my chest and moving felt like evicting a tiny, purring landlord. |
| 5 | 89 | Sorry, I overslept: I set five alarms and slept through them like a museum tour of bells. |
| 6 | 89 | I overslept because my blanket achieved sentience and filed for custody of me until noon. |
| 7 | 100 | Sorry I overslept — in my dream I was already at work, and I didn't want to wake up and do it twice. |
| 8 | 79 | I overslept; my snooze button has seen things and now works for the other side. |
| 9 | 95 | Sorry, I overslept — my pillow whispered 'five more minutes' in the voice of a trusted advisor. |
| 10 | 104 | I overslept because the sun rose without sending a calendar invite, and I don't attend uninvited events. |
| 11 | 99 | I overslept — my alarm clock retired mid-shift and left only a note saying 'you know what you did.' |
| 12 | 113 | Sorry, I overslept: I hit snooze for five minutes and my blanket turned it into a three-hour hostage negotiation. |

## Analysis

- Criterion 1 (works as an excuse): all twelve give a reason for sleeping in.
  Candidate 8 is more a joke about snoozing than a reason, and 10 blames the
  sun rather than explaining the sleep, so both start a step behind.
- Criterion 2 (fresh turn): alarms (5, 11), snooze buttons (8, 12), cats (4),
  and blankets (6, 12) are the reheated shelf. Treating a dream as a film you
  refuse to leave before the post-credits scene (1) is a turn the headliner
  has not heard twice; candidate 7's dream-of-work is a familiar bit with a
  decent twist, and 3's loading screen is fresh but narrower (gamers only).
- Criterion 3 (single reading): candidate 1 needs no explanation — everyone
  knows staying for the post-credits scene. Candidate 2 is funny but asks the
  reader to track a treaty and a ratification inside 118 characters.
- Criterion 4 (concrete detail): "credits" and "post-credits scene" are
  specific, visual, and modern; they carry the joke without any alarm or
  Monday groaning.
- Criterion 5 (tight): at 99 characters candidate 1 leaves headroom under the
  120 gate and has no padded word; the rhythm is apology, cause, punch.

## Why the winner wins

Candidate 1 is the freshest turn that still reads instantly as an oversleeping
excuse: the speaker was not lazy, just committed to the full cinematic
experience. The draft in `main.py` only said the dream "had credits"; the
final line adds staying through them for the post-credits scene, which is the
actual punchline and the reason the sleep ran long.

## Final line (99 characters)

> Sorry I overslept — my dream ran long, and I stayed through the credits for the post-credits scene.
