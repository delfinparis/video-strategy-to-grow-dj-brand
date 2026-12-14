---
lane: "evergreen"
carousel_for: "The swap for calling another agent about a live listing without identifying yourself or naming the property, from ST-0021 (data/stupid-things.md, target: sideways)"
hook_family: "mirror"
slide_count: "5"
goal: "engagement"
theme: "light"
byline: "none"
series_mark: "KALE REALTY"
generated: "2026-12-14"
reskinned_from: "KIRP-2026-12-14-the-anonymous-caller-carousel"
---

# Carousel: the anonymous caller

Today's two rotation slots, per `data/carousel-topic-rotation.json`: `do-this-dont-do-that`
(`last_used: 2026-12-11`) is the unambiguous oldest, built here. The second-oldest ties at
`last_used: 2026-12-12` between `dont-make-this-mistake` and `kirp-guest-tip`; this build
resolves the tie to `kirp-guest-tip` (companion deck:
`KIRP-2026-12-14-the-30-day-grip-carousel.md`), for the reason explained in that file.

Sourced per Step 2(d), the `data/stupid-things.md` bank, since neither today's nor yesterday's
news brief (`data/news-briefs/2026-12-13.md`) carries a do-this-dont-do-that angle that hasn't
already run as a carousel. Checked the brief's three Realtor Tips options first (ST-0001, the
overpricing bank entry's build note confirms it ran as
`KIRP-2026-10-07-win-the-appointment-carousel.md`; ST-0014 overlaps
`KIRP-2026-10-08-only-call-when-you-need-something-carousel.md`; ST-0017 has run twice). Pulled
the wider bank instead with `python3 scripts/stupid_things.py pick --count 8 --stdout` and
checked each returned option against `scripts/carousels/*.md`: ST-0056 (neighborhood knowledge),
ST-0010 (disclosure), ST-0052 (kickbacks), and ST-0005 (listing photos) have all already run.
ST-0038 is retired, merged into ST-0001. Landed on **ST-0021**, "calling another agent without
identifying yourself or naming the listing" -- zero hits for "identify," "anonymous," or "who is
this" across the carousels directory, so it is unused on this surface.

No sourceable statistic exists for this practice (the bank entries with real numbers for
calling/showing etiquette -- ST-0025, ST-0026 -- both carry a `receipt.status: retired` flag
from the 2026-09-10 audit because the cited pages don't say what the bank claimed). Rather than
force a number or borrow one of the retired claims, this deck ships with no numeric claim at
all, which Rule 1 permits: the standard only bans a fabricated or unverifiable number, not a
deck that simply doesn't use one. The payload is a process fix (the exact opening line), which
is its own "Actual Tip" per editorial-standards.md.

**The one idea:** a listing agent juggling dozens of active listings can't act on an anonymous
"is it still available" call. The fix costs the caller nothing and gets them a faster answer:
name, brokerage, address, ask, in one breath.

Hook family `mirror` (shows the caller their own call from the other agent's side of the phone),
differing from today's companion deck (`insider-drop`) and from the most recent carousel file
committed before today (`KIRP-2026-12-13-the-pipeline-you-stopped-working-carousel.md`,
`swap-list`).

No `kirp_guest` field -- sourced from the Stupid Things bank, not a Keeping It Real guest.
Reskins to KR cleanly.

---

## SLIDE 1 -- HOOK
**Headline:**
Stop calling listing agents like a stranger.

**Subhead:**
The exact opening line that gets you a callback in minutes, not tomorrow.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
"Hey, is it still available?" Who is this?

**Subhead:**
That's the call every listing agent with forty open listings dreads answering.

---

## SLIDE 3 -- THE TURN

**Headline:**
No name, no brokerage, no address. Now they're playing twenty questions.

**Body:**
A listing agent managing dozens of active properties can't act on a call that gives them nothing to go on. No name means no reason to drop what they're doing. No address means they're guessing which of their listings you even mean. The buyer waiting on the other end of that call is the one who actually pays for the delay. **The fix isn't a longer call. It's a better first ten seconds.**

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
Say this in your next call about a listing

**Numbered list:**
1. **Lead with your name and brokerage.** Give the agent a reason to drop what they're doing for you specifically.
2. **Name the property by its address, never "the one on Elm."** They've got multiple listings live. The address is the only way to say which one without a guessing game.
3. **State exactly what you need, in the same breath.** Access code, a showing time, or an offer question, not a vague "is it still available."
4. **Leave one callback number.** Two numbers across a text and a voicemail means they call you back twice to reach you once.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
Name, brokerage, address. Every call, no exceptions.

**Subhead:**
That's the entire gap between a callback in ten minutes and one tomorrow.

---

## Data Source

No numeric or statistical claim appears anywhere in this deck. The practice and its fix are
drawn from `data/stupid-things.md` (ST-0021), a process observation, not a sourced figure; no
number was manufactured to fill the slot.

## Social Captions

### LinkedIn
If your brokerage never taught you the opening line that gets a faster callback from another agent, ask what else they skipped training you on.

### Instagram
Agents who never got taught the basics, like naming yourself and the address on a call, usually never got taught the bigger stuff either, worth asking your brokerage why.

### Facebook
Chicago agents, the small training gaps add up, if nobody ever walked you through a simple call script, find out what Kale actually teaches.

Zero hashtags on LinkedIn, Instagram, and Facebook per CLAUDE.md's social-caption rule
(2026-10-19), which overrides the 3-5 hashtag note in the placeholder this file was generated
with and in `docs/series/carousel-standard.md`. One sentence per platform, no em dashes, no
engagement ask; aimed at an agent weighing a move rather than at the KIRP podcast audience.
