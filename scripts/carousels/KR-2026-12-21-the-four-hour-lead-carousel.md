---
lane: "evergreen"
carousel_for: "Stupid Things bank entry ST-0063 (fresh, never built): taking four hours to respond to a new lead, then blaming the lead quality instead of the response time"
hook_family: "mirror"
slide_count: "5"
goal: "engagement"
theme: "light"
byline: "none"
series_mark: "KALE REALTY"
generated: "2026-12-21"
reskinned_from: "KIRP-2026-12-21-the-four-hour-lead-carousel"
---

# Carousel: the four-hour lead

Today's two rotation slots, per `data/carousel-topic-rotation.json`: `dont-make-this-mistake`
(`last_used: 2026-12-18`) is the oldest, built here. Second-oldest is a tie between `stat` and
`do-this-dont-do-that` (both `last_used: 2026-12-19`); resolved to `stat` (earlier in the
rotation file's `topics` list order), built as the companion deck. `market-tip` and
`kirp-guest-tip` were both used 2026-12-20 and are not in play today.

Sourced per Step 2(b-fallback) via the Stupid Things bank (`data/stupid-things.json`), which this
repo's own carousel-standard treats as the realtor-tip source for this lane. Checked every
`dont-make-this-mistake` carousel already in `scripts/carousels/` before picking: the three
options surfaced in yesterday's news brief (ST-0001 pricing-to-win, ST-0014 after-closing
silence, ST-0017 vanishing-before-closing) have each already run at least twice in this lane.
Went to the full bank instead and confirmed, by checking every carousel file in the repo, that
**ST-0063 has never been built here** (42 of the bank's 86 entries are still unused in this
lane; ST-0063 is one of them).

**Re-verified the receipt at build time, per CLAUDE.md:** ST-0063 carries no sourced percentage
(`receipt.status: "needed"` in the bank) and the two nearby entries' sightings that do cite
figures (ST-0009, ST-0016) failed this repo's 2026-09-10 batch re-verification. Rather than
borrow an unverified number, this deck makes **no statistical claim at all** -- the mistake and
the fix stand on their own, per Rule 1's instruction to build a different angle rather than
soften an unsourceable claim into one.

**The one idea:** a slow response to a new lead gets blamed on the lead, when the lead was fine
and went cold waiting for a callback -- the fix is a response-time standard, not a different
lead source.

Hook family `mirror` (self-recognition: "that's my Tuesday"), differing from the companion deck
today (`myth-bust`) and from the two most recent carousel files committed before today
(`KIRP-2026-12-20-the-twenty-percent-market-carousel.md`, `named-stakes`;
`KIRP-2026-12-20-the-seven-minute-plan-carousel.md`, `one-tactic-breakdown`).

No `kirp_guest` field -- this is a bank-sourced tactical deck, not a Keeping It Real guest tip.
Reskins to KR cleanly.

---

## SLIDE 1 -- HOOK
**Headline:**
You waited four hours. Then blamed the lead.

**Subhead:**
The lead wasn't bad. It went cold waiting on you, and that feels the same from the outside.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
Most "bad leads" are just slow follow-up wearing a disguise.

**Subhead:**
A lead that goes quiet after one text usually went quiet on you first.

---

## SLIDE 3 -- THE TURN

**Headline:**
Speed isn't a nice-to-have. It's the whole answer.

**Body:**
Someone who fills out a form is interested right then, not whenever you get around to it. Every
hour you wait, somebody else answers first, and when you finally call, it reads as disinterest
instead of patience. Blaming the vendor or the lead type is easier than timing your own response,
and it's also wrong more often than agents think. **The lead didn't go cold. You let it.**

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
What to do differently with your next lead

**Numbered list:**
1. **Treat every new lead like a fire alarm.** A text and a call inside five minutes, every
   time, during working hours. Notifications on, no exceptions.
2. **Turn on an instant auto-text for after hours.** The lead needs to hear something from you
   before they've closed the tab and called the next name on the list.
3. **Run a real cadence before you call a lead dead.** Vary text, call, and email across the
   first two weeks. No lead gets fewer than six to eight touches before it's marked lost.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
The next lead that comes in, time yourself. If it takes more than five minutes to answer, that's
the fix, not the lead source.

**Subhead:**
Pull your CRM's response-time report before you blame the vendor again.

---

## Data Source

This deck makes no statistical claim, so there is no figure to source. The mistake and the fix
are drawn from this repo's Stupid Things bank entry `ST-0063` ("Taking four hours to respond to
a new lead, then blaming the lead quality"), `data/stupid-things.json`, target: self, status:
banked, receipt status: needed. Per Rule 1, an unsourceable number gets dropped rather than
softened into a claim -- this deck runs the tactic qualitatively instead.

## Social Captions

Written fresh for an agent weighing a move, not carried over from the KIRP deck. Per
CLAUDE.md's current caption rule (2026-10-19, overriding this template's older 3-5
hashtag note), each is one sentence, zero hashtags on LinkedIn, Instagram, and
Facebook, no em dashes, no engagement asks.

### LinkedIn
Most of the leads agents call bad are just leads that sat too long before anyone called back.

### Instagram
If your last few leads went cold, check your response time before you check the lead source.

### Facebook
Chicago agents, a lead isn't dead until you've actually tried it six or eight times over two weeks.
