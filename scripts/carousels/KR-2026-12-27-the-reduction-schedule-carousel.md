---
lane: "evergreen"
carousel_for: "ST-0001 in the Stupid Things bank (taking a listing at a price the comps don't support to win the appointment), paired with Realtor.com's week-four-vs-week-eighteen pricing research, built out as the open angle 'put the reduction schedule in writing up front'"
hook_family: "mirror"
slide_count: "5"
goal: "engagement"
theme: "dark"
byline: "none"
series_mark: "KALE REALTY"
generated: "2026-12-27"
reskinned_from: "KIRP-2026-12-27-the-reduction-schedule-carousel"
---

# Carousel: the reduction schedule

Today's two rotation slots, per `data/carousel-topic-rotation.json`: `dont-make-this-mistake`
is the unambiguous oldest (`last_used: 2026-12-24`), built here. The second-oldest ties at
`last_used: 2026-12-25` between `stat` and `do-this-dont-do-that`; `stat` wins the tie-break
(listed first of the two in the rotation file's `topics` array, the same convention the
2026-12-25 and 2026-12-26 decks used), built as the companion deck,
`KIRP-2026-12-27-the-affordability-number-carousel.md`.

Sourced per Step 2(b)/(d): no `data/news-briefs/2026-12-27.md` exists yet. Yesterday's brief
(`2026-12-26.md`) leads with the Realtor Tips section of `data/stupid-things.md`, which carries
ST-0001 (overpricing a listing to win the appointment) with an **open** angle not yet built on
any surface: "put the reduction schedule in writing up front so a cut is a plan instead of a
panic." Checked `scripts/stupid-things/*.md` and `scripts/carousels/*.md` for "reduction
schedule" and "ST-0001" first -- the practice has run as two different video angles
(`STUPID-001`, 2026-08-13, and a board-only script, 2026-09-11) but this specific open angle has
not been built on any surface, and no carousel in this repo has used ST-0001 at all. A carousel
is a different format from either filmed script, so this is new copy, not a repeat.

The receipt is ST-0001's own banked one: Realtor.com's research (published 2026-06-11, senior
economist Joel Berner) found homes going under contract around the four-week mark sell 1.8
percent above the month's average asking-price ratio, while homes still on market at eighteen
weeks close 1.3 percent under it, a gap Realtor.com itself frames as more than 3 percentage
points. `status: confirmed`, re-verified 2026-09-10 in the batch audit of all 39 confirmed
receipts and not among the 19 the audit found false or the 11 it found partly wrong. Re-checked
the banked claim against the bank file before writing; using it as banked, not independently
re-fetched this morning.

**The one idea:** the agent who wins the listing with the highest number isn't ahead, they're
borrowing against the next six weeks of price cuts the seller will have to live through. Hook
family `mirror` (the agent recognizes their own listing appointment, not a stranger's mistake),
not used in the last several committed files; differs from today's companion deck
(`named-stakes`) and from the two most recently committed files before today
(`KIRP-2026-12-26-the-insurance-number-carousel.md`, `pov-relatable`, and
`KIRP-2026-12-26-the-walk-away-advice-carousel.md`, `myth-bust`).

No `kirp_guest` field -- sourced from the Stupid Things bank and Realtor.com's own research, not
a Keeping It Real guest tactic. Reskins to KR cleanly.

---

## SLIDE 1 -- HOOK
**Headline:**
You've lost a listing to a **bigger** number.

**Subhead:**
That seller is about to pay for it.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
The agent who promised the seller more didn't sell the house faster.

**Subhead:**
They sold the seller a number nobody was going to pay.

---

## SLIDE 3 -- THE TURN

**Headline:**
Speed to contract is the real price tag, not the number on the sign.

**Body:**
Realtor.com's research on home sales found listings that go under contract around the four-week
mark sell 1.8 percent above the month's average asking-price ratio. Listings still sitting at
eighteen weeks close 1.3 percent under it, a gap Realtor.com itself calls more than 3 percentage
points (published 2026-06-11, senior economist Joel Berner). A listing priced to win the
appointment doesn't get tested once. It gets tested every week it sits, and every price cut
after that teaches the next buyer to wait for one more.

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
What to say before you give a seller a number

**Numbered list:**
1. **Pull the three closest comps before you walk in.** If the seller says another agent
   already named a higher number, ask what comps they showed, not what number they said.
2. **Say the honest number first, out loud.** "I'll tell you what it's worth. I won't tell you
   what you want to hear."
3. **If the seller wants to test high anyway, write the reduction schedule into the listing
   agreement that day.** A cut on a schedule reads as a plan. A cut with no schedule reads as
   you were wrong.
4. **Track the real cost of sitting, not just the days on market.** Listings under contract by
   week four sell 1.8 percent above the asking average. Listings still active at week eighteen
   close 1.3 percent under it.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
The bigger number doesn't make the house sell faster. It just moves up the first price cut.

**Subhead:**
Come back with the honest one. That seller will need it in about a month.

---

## Data Source

- **Claim:** "Homes that go under contract around the four-week mark sell 1.8 percent above the
  month's average asking-price ratio, while homes still on market at eighteen weeks close 1.3
  percent under it, a gap of more than 3 percentage points."
  - Source: Realtor.com research release, published 2026-06-11, senior economist Joel Berner.
    https://www.prnewswire.com/news-releases/by-week-four-your-listing-is-either-getting-offers-or-price-cuts-302797293.html
  - Who was measured: active home listings and their time-to-contract against asking price
    (Realtor.com's own listing data), not agent- or consumer-reported.
  - Status: confirmed. Banked in `data/stupid-things.md` (ST-0001) as `status: confirmed`,
    re-verified 2026-09-10 in the full 39-receipt batch audit and not flagged false or partly
    wrong. Used here as banked, not independently re-fetched this morning.
- **Fabrication audit:** the two figures on this deck (1.8 percent, 1.3 percent, and the "more
  than 3 percentage points" framing Realtor.com itself used) trace to the single receipt above.
  No new stat was introduced. The slide 4 payload and slide 5 takeaway are tactics and
  restatements, not new factual claims.

## Social Captions

_Written fresh for Kale, not carried over from the KIRP deck. Zero hashtags on LinkedIn,
Instagram, and Facebook per the current caption rule (`docs/caption-and-hashtag-strategy.md`
Rule 0, 2026-10-19), which overrides the older 3-5 hashtag guidance. One sentence each, no em
dashes, no engagement ask._

### LinkedIn
If your brokerage never taught you the honest pricing conversation, you are the one losing listings to agents who lie about the number.

### Instagram
Losing a listing to a bigger number is a training problem, not a talent problem, ask what your brokerage actually teaches you about it.

### Facebook
A seller who got promised a bigger number is going to need your honest one in about a month, find out if your brokerage trains you for that call.
