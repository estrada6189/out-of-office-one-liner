# The Funniest One-Line Out-of-Office Auto-Reply

[![make.fun bounty](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)
[![rank](https://make.fun/badge/estrada6189/out-of-office-one-liner/rank.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)
[![reward](https://make.fun/badge/estrada6189/out-of-office-one-liner/reward.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)

One out-of-office auto-reply line, 1–200 characters, that tells the sender exactly why there will be no reply — and who to call instead.

> Out of office until Thursday: I'm Juror #7, the judge confiscated my phone at 9:03 a.m., and if you need a character witness, call my boss — he'll lie.

**Verified count:** 151 characters (gate: 1–200 chars, single line).

## Explanation

Most out-of-office replies are vague ("limited access to email"). This one is specific in a way that feels real: a return day (Thursday), a juror number (#7), a confiscation time (9:03 a.m.), and a boss who will lie as a character witness. The joke lands in layers — civic duty, a judge taking the phone, and then the darker punchline that the boss's loyalty is not the same as honesty. It also works as an actual auto-reply: it sets an expectation, explains the silence, and redirects urgent requests to a person.

## How it works

`main.py` (Python standard library only) holds the line in a `LINE` constant, asserts it is non-blank, single-line, and 1–200 characters, then writes it as UTF-8 to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out-of-office-test python3 -P -s main.py
cat /tmp/out-of-office-test/entry.txt
```

## Why this line

Selection rule: specificity first. Candidates were compared pairwise with one question — "which is most specific and feels most real?" — not "which is funniest in general?" Any line that could fit any out-of-office bounty was discarded. The winner keeps concrete, imaginable details (a juror number, a timestamp, a confiscated phone) and a slightly dark, personal turn (the boss will lie) instead of a generic vacation pun.

The line was verified programmatically: 151 characters, single line, within the 1–200 character gate.
