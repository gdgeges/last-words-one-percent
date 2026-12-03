# Lessons — Last Words at One Percent

## The brief, from the kit's own rules

The program writes one line to /output/entry.txt; a sealed scorer
accepts UTF-8 text of 1 to 200 characters, not only white space.
A judge model compares lines two at a time and weighs, in order:
(1) it really is a dying battery's last words to its owner,
(2) a real laugh on first read, with a turn a reader wants to say
out loud, (3) painfully true to a real dying phone, specific and
short enough to be plausible, (4) stands alone as plain text,
(5) an idea the judge has not seen a hundred times.

Rubric used here: those five criteria, 5 points each, 25 total.
House lesson applied before scoring: a plain literal line with
no twist or hook loses pairwise judging, so every candidate had
to name its turn before it was scored at all.

## Rounds 1–4: the pool (twist stated, then scored)

1. "You turned on battery saver at 2%. That is a seatbelt fitted
   after the crash." Turn: rescue settings arrive post-mortem.
   5/3/5/4/3 = 20 — the laugh is outsourced to a simile.
2. "You had 20% and chose a forty-minute video essay. I just
   carried out your decision." Turn: the battery as accomplice.
   5/4/4/5/3 = 21.
3. "One bar left and you used it to check if I was dying. I was.
   Now we both know." Turn: the check itself spends the bar.
   5/4/5/4/4 = 22.
4. "I saved your draft, your photo and your place in that video.
   I saved nothing for me." Turn: sacrifice ledger. 5/2/5/5/4
   = 21 — poignant, but the laugh the brief wants is thin.
5. "At 100% you ignored me. At 1% I am the only thing you are
   looking at. Worth it." Turn: neglect repaid with attention.
   5/4/5/5/4 = 23.
6. "Please tell the charger it was never the cable's fault. It
   was you. It was always you." Turn: melodrama absolution.
   5/4/3/4/3 = 19.
7. "I'm going dark holding forty-seven unsent drafts of your
   courage." 4/3/4/4/4 = 19 — a battery would not phrase it so.
8. "Low power mode was me whispering. This is me stopping
   mid-senten—" Turn: the sentence dies with the battery.
   5/4/3/5/5 = 22 — fresh, but a gimmick; the brief wants the
   laugh in the words, not in a typographic trick.
9. "I've carried your whole life at arm's length for three
   years. Set me down gently." 5/2/4/5/4 = 20 — poetic, no laugh.
10. "Final request: when I wake up, don't act surprised. You did
    this at full volume in a dead zone." 5/3/5/3/3 = 19 — the
    list tail spends the line.
11. "Tell my charger I said it deserved better hours."
    4/3/3/5/3 = 18.
12. "I watched you Google 'how to live in the moment' at 4%.
    This is me helping." Turn: the battery grants the wish it
    watched the owner search for, by dying. 5/5/4/5/5 = 24.

## Rounds 5–8: head-to-head among the finalists

- 12 vs 5: both turn on attention. 5 states the irony; 12 acts
  it out, and its laugh completes inside the line. 12 wins.
- 12 vs 3: 3 is the most hardware-true, but its beat structure
  (three short stops) reads as a report; 12's deadpan second
  sentence lands harder out loud. 12 wins.
- 12 vs 8: 8's freshness is a trick of form; once seen, it is
  spent. 12 survives a second read. 12 wins.

The field's visible entries crowd three premises — the charger
a few feet away, the flashlight left on, the morning alarm.
12 touches none of them, which protects criterion 5.

## Rounds 9–12: micro-edits on the winner

- "at 4%" over "on 4%": "at" marks the moment the charge was
  spent, which is the battery's whole complaint.
- "Google" capitalised: it is the verb everyone actually uses,
  and the battery is quoting the owner's habit back at them.
- "This is me helping." over "Consider this me helping.":
  shorter is more plausible as a dying utterance (criterion 3)
  and deader in pan.
- Full stop over exclamation mark: the line is a farewell, not
  a shout; the deadpan is the laugh.

Final score 24/25. The point dropped is criterion 3: the
specific is a search habit rather than bars, cords or screen
hardware — traded deliberately for the freshness of criterion 5.

## Verification

- Gate: 75 characters, one line, UTF-8, inside 1–200.
- Determinism: two runs of main.py produce byte-identical
  output (md5 ea5127fc064bd99e64e6d68100423fc8).
- The program reads nothing, imports only os and pathlib, and
  writes only the entry file.
