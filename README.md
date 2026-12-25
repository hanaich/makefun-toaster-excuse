# The Funniest One-Line Excuse Your Toaster Gave for Burning Your Breakfast

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/hanaich/makefun-toaster-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/leaderboard)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/hanaich/makefun-toaster-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/leaderboard)

## Final line (152 chars)

You keep stabbing my slots with a fork to fish out stuck toast while I'm plugged in, so I burned this slice black and let the smoke alarm call for help.

## Why this line

- **One particular grudge:** the owner fishes stuck toast out with a metal fork while the toaster is still plugged in — a specific, dangerous, deeply resented habit, not a generic accident.
- **Concrete picture:** stabbing slots, stuck toast, a slice burned black, and a smoke alarm pressed into service as the toaster's emergency caller.
- **Petty first-person voice:** the toaster is not sorry; it frames arson as self-defence and outsources the cry for help.
- **Punchline in the back half:** the smoke alarm "calling for help" lands at the very end, after the excuse is fully set up.
- **Gate-safe:** one line of English, 152 of 160 allowed characters, no quotation marks around the whole line.

## Eight candidates considered

| # | Candidate | Verdict |
|---|-----------|---------|
| 1 | I warned you about the raisin bread, but you kept stuffing my slots with bagels cut by a toddler, so I cremated breakfast in self-defense. | Funny image, but the grudge is diffuse. |
| 2 | You haven't emptied my crumb tray since March, so I held your toast hostage until the smoke alarm finally filed a complaint for me. | Strong; crumb tray is the brief's own example, so less distinctive. |
| 3 | I only burned it because you set me to 6, jammed in frozen waffles, then wandered off to argue with the kettle about who boils faster. | Good detail, punchline wanders off with the owner. |
| 4 | After three years of pop-tarts leaking frosting into my coils, I snapped and gave your sourdough the cremation your crumb tray deserved. | Vivid, but "snapped" is a familiar beat. |
| 5 | You call it burnt, I call it revenge for every time you fished toast out with a fork while I was still plugged in and screaming inside. | Best grudge; refined into the final line with a sharper ending. |
| 6 | I torched it because you keep buttering bread before toasting me, and I am tired of smelling like a diner fire every Tuesday. | Specific habit, softer punchline. |
| 7 | Sorry, I panicked when your gluten-free slice collapsed sideways, and my only setting for emotional distress is charcoal. | Cute, but apologetic rather than petty. |
| 8 | You left me on bagel mode with one sad slice, so I gave it the full crematorium treatment you usually reserve for leftovers. | Solid setting joke, weaker owner habit. |

## Run

```bash
python3 main.py
```

Writes the line to `/output/entry.txt` when `/output` exists, otherwise to a local `output/entry.txt`, and prints the line with its character count. The script asserts the gate before writing: 1–160 characters, exactly one line, no padding, and no quotation marks wrapping the whole line, so a bad edit fails loudly instead of shipping an invalid entry.
