---
lane: "evergreen"
carousel_for: "Stupid Things bank entry ST-0064 (fresh, never built in this lane): marking a new lead dead after one unanswered text, instead of running a real follow-up cadence"
hook_family: "mirror"
slide_count: "5"
goal: "engagement"
theme: "light"
byline: "none"
series_mark: "KALE REALTY"
generated: "2026-12-24"
reskinned_from: "KIRP-2026-12-24-the-one-and-done-text-carousel"
---

# Carousel: the one-and-done text

Today's two rotation slots, per `data/carousel-topic-rotation.json`: `dont-make-this-mistake`
(`last_used: 2026-12-21`) is the unambiguous oldest, built here. The second-oldest is a tie at
`last_used: 2026-12-22` between `market-tip` and `do-this-dont-do-that`; `market-tip` wins the
tie-break (listed first of the two in the rotation file's `topics` array), built as the
companion deck (`KIRP-2026-12-24-the-price-flip-carousel.md`). `stat` and `kirp-guest-tip` were
both used 2026-12-23 and are not in play today.

Sourced per Step 2(b-fallback), the same path the 2026-12-21 deck in this lane used: no fresh
angle for this lane surfaced in yesterday's news brief (`data/news-briefs/2026-12-23.md` -- its
three Realtor-tip options are ST-0001, ST-0014, and ST-0017, all of which have already run
multiple times as `dont-make-this-mistake` carousels per the repo's own files), so this deck
went to the full Stupid Things bank (`data/stupid-things.json`), which this repo's carousel
standard treats as the realtor-tip source for this lane. Checked every `dont-make-this-mistake`
carousel already in `scripts/carousels/` (grepped every `ST-00##` reference across the folder)
before picking: **ST-0064 has never been built in this lane** (38 of the bank's 86 entries are
still unused here; ST-0064 is one of them).

**Re-verified the receipt at build time, per CLAUDE.md:** ST-0064 carries `receipt.status:
"needed"` in the bank, and its own `flag` field says explicitly not to use the "44% of agents
quit after one follow-up" figure -- it failed the repo's 2026-09-10 batch re-verification
(neither that figure nor the paired "six-or-more-attempts" conversion claim appears on the cited
JustCall page). Rather than borrow an unverified number, this deck makes no statistical claim at
all. The mistake, the fix, and the line "nobody complains, and that is the whole problem" carry
it on their own, per Rule 1's instruction to build a different angle rather than soften an
unsourceable claim into one.

**The one idea:** a lead that does not answer one text is not dead, it is a lead you stopped
contacting after one try, and the agent never finds out because nobody is left to complain about
the silence.

Hook family `mirror` (self-recognition: "that's my Tuesday pipeline"), last used
`KIRP-2026-12-21-the-four-hour-lead-carousel.md`; differs from today's companion deck
(`pattern-reveal`) and from the two most recently committed files before today
(`KIRP-2026-12-23-the-affordability-blocker-carousel.md`, `data-card`, and
`KIRP-2026-12-23-the-coin-flip-referral-carousel.md`, `one-tactic-breakdown`).

No `kirp_guest` field -- this is a bank-sourced tactical deck, not a Keeping It Real guest tip.
Reskins to KR cleanly.

---

## SLIDE 1 -- HOOK
**Headline:**
One text. No reply. You called it **dead.**

**Subhead:**
The lead did not go cold. You stopped on attempt one.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
A new lead comes in. You text once. Nothing. You move on.

**Subhead:**
That lead is still sitting there, waiting on a call you never made.

---

## SLIDE 3 -- THE TURN

**Headline:**
Nobody complains about this. That's the **problem.**

**Body:**
A bad showing gets a complaint. A blown closing gets a complaint. A lead that goes quiet after
one unanswered text gets nothing, because there is no one left on the other end of it to speak
up. You marked it dead, so it is dead to you, and you never find out it would have answered
a phone call or a different text two days later. The lead did not reject you. You stopped
before you gave it a real chance to say yes.

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
Run this instead of one text and done

**Numbered list:**
1. **Call within the first hour, every time.** A text can sit unread for days. A call either
   connects or it doesn't, and you find out fast.
2. **Vary the channel on every attempt.** Text, then call, then email, then text again at a
   different time of day. One channel failing is not the lead failing.
3. **Give every lead at least six tries over ten to fourteen days before you call it dead.** One
   unanswered text is attempt one of a cadence, not a verdict.
4. **Put the cadence on a calendar, not in your memory.** The lead goes cold when you forget to
   follow up, not when the lead decides to ignore you.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
A lead isn't dead. You just stopped trying.

**Subhead:**
Run the full cadence before you write anyone off.

---

## Data Source

- **Claim:** ST-0064's practice description and the "nobody complains, and that is the whole
  problem" framing.
  - Source: `data/stupid-things.json`, entry `ST-0064`, fields `practice`, `looks_like`,
    `who_complains`, and `swap`.
  - Who was measured: not applicable -- a described agent behavior pattern, not a statistic.
  - Status: confirmed (bank entry, re-read in full at build time).
- **No percentage, ratio, or statistic appears anywhere on this deck.** The bank's own cited
  figure ("44% of agents quit after one follow-up," JustCall) carries a `flag` instructing
  writers not to use it: it failed the repo's 2026-09-10 batch re-verification against the
  cited source page. No number was invented to replace it, per Rule 1's qualitative fallback.
- **Fabrication audit:** zero numbers on any slide or caption. The deck runs entirely on the
  described mistake and the described fix.

## Social Captions

_Written fresh for Kale, not carried over from the KIRP deck. Zero hashtags on LinkedIn,
Instagram, and Facebook per the current caption rule (`docs/caption-and-hashtag-strategy.md`
Rule 0, 2026-10-19). One sentence each, no em dashes, no engagement ask._

### LinkedIn
If no one at your brokerage ever taught you a real follow-up cadence, a lead going quiet after one text is a training gap, not a bad lead.

### Instagram
One unanswered text does not mean a lead is dead, it means nobody ever gave you a cadence to run instead.

### Facebook
Chicago agents, if leads keep going cold after one text, ask your brokerage what system it actually gives you to stop that.
