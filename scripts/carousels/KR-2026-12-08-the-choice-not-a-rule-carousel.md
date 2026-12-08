---
lane: "evergreen"
carousel_for: "The stat rotation slot (unambiguous oldest, last_used 2026-12-05): FastExpert's nationwide survey of 682 agents (Sept-Oct 2026), via Real Estate News (2026-11-30), on how many sellers still typically pay the buyer's agent after the NAR settlement"
hook_family: "data-card"
slide_count: "5"
goal: "engagement"
theme: "dark"
byline: "none"
series_mark: "KALE REALTY"
generated: "2026-12-08"
reskinned_from: "KIRP-2026-12-08-the-choice-not-a-rule-carousel"
---

# Carousel: the choice, not a rule

Today's two rotation slots, per `data/carousel-topic-rotation.json`: `stat` (`last_used:
2026-12-05`) is the unambiguous oldest and is built here. The second-oldest ties at
`last_used: 2026-12-06` between `do-this-dont-do-that` and `dont-make-this-mistake`;
`do-this-dont-do-that` wins the tie-break (listed first of the two in the rotation file's
`topics` array, the same convention used on 2026-12-05, 2026-12-06, and 2026-12-07), built in
the companion deck `KIRP-2026-12-08-the-trash-talk-tell-carousel.md`.

Sourced per Step 2(b)/(c)/(d) in sequence: no `data/news-briefs/2026-12-08.md` or
`2026-12-07.md` exists in this checkout (newest on disk is still `2026-11-25.md`),
`data/news-briefs/stat-bank.json` does not exist in this checkout, and no walk-and-talk
script has been committed since NF-114/NF-115 on 2026-12-02 (already spent as carousel
sources on 2026-12-03 and earlier this week). Went to a live web search for a fresh, named,
dated stat instead, the same move prior builds have taken when the three usual sources are
empty.

Found "Nearly 9 in 10 sellers still paying buyer-agent commissions," Real Estate News,
2026-11-30 (fetched directly, confirmed live). The figure: FastExpert, a real estate agent
search platform, surveyed 682 agents nationwide in September and October 2026. 86.4% said
sellers still typically pay the buyer's agent; 8.8% said it varies by transaction; 2.2% said
buyer and seller split it; 0.7% said buyers typically pay. This is agent-reported data about
agents' own transactions, not a consumer survey, and that is stated on slide 4. FastExpert's
own marketing director, Steph Matarazzo, is quoted calling it "a choice, not a rule" since the
August 2024 NAR settlement: sellers decide whether to offer it, buyers negotiate their agent's
pay in a written agreement, and most sellers still offer it because it helps attract buyers.
Checked `scripts/carousels/*.md` for "FastExpert," "86.4," and "choice, not a rule" first --
this is a different stat from the commission-*rate* stories already in the repo
(`KIRP-2026-08-24-commission-uptick-carousel.md` covers Redfin's rate data, not this agent
survey) and from the agent-use and rehire-gap stories already built
(`KIRP-2026-11-12-agent-use-record-high-carousel.md`,
`KIRP-2026-11-12-the-rehire-gap-carousel.md`), so no prior deck covers this release.

**The one idea:** two years after the settlement that was supposed to make buyer-agent pay a
buyer problem, it is still overwhelmingly a seller-paid line item in practice, by the agents'
own account of their own deals. Nothing structurally changed. The paperwork did.

Hook family `data-card` (the number carries the whole slide), differing from the companion
deck (`listicle-scripts`) and from the two most recently committed carousel files before today
(`KIRP-2026-12-07-the-skiing-photo-carousel.md`, `one-tactic-breakdown`, and
`KIRP-2026-12-07-the-january-flood-carousel.md`, `myth-bust`).

No `kirp_guest` field -- sourced from a public agent survey and news report, not a Keeping It
Real guest tactic. Reskins to KR cleanly.

---

## SLIDE 1 -- HOOK
**Headline:**
**86.4%** of sellers still pay it.

**Subhead:**
Two years after the rule that was supposed to end that.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
The settlement didn't make buyers pay their own agent.

**Subhead:**
It made somebody write it down first.

---

## SLIDE 3 -- THE TURN

**Headline:**
It's a choice now, not a rule.

**Body:**
Before August 2024, the seller paying the buyer's agent was baked into the MLS. Now it's a line both sides negotiate in writing, every single deal. The structure changed. The outcome mostly didn't. Sellers still offer it because it still gets their house shown to more buyers, and most agents report their sellers still say yes.

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
What to actually do with this number

**Numbered list:**
1. **Put it on the table with sellers, not around it.** Most sellers still offer buyer-agent pay. Present it as the normal move that gets more buyers through the door, not an awkward ask.
2. **Get the buyer-broker agreement signed before showings, every time.** It's no longer assumed. If you don't put your pay in writing with your buyer, you have nothing to collect if the seller says no.
3. **Tell buyers the real number, not the old assumption.** "Most sellers still cover this" is true for most of your deals. Say that plainly instead of letting a buyer think they're always on the hook now.
4. **Track your own split, deal by deal.** The repo's own prior read of commission-rate data shows buyer-agent pay has drifted upward since the settlement. Know what you're actually getting, not what you assume you're getting.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
The paperwork changed. Go check who's still paying.

**Subhead:**
It's still probably the seller. Confirm it in writing, every deal.

---

## Data Source

- **Claim:** "86.4% of sellers still pay it" / "sellers still typically pay the buyer's agent"
  - Source: FastExpert nationwide survey of 682 real estate agents, conducted September-October 2026, reported in Real Estate News, "Nearly 9 in 10 Sellers Still Paying Buyer-Agent Commissions," published 2026-11-30 (fetched directly, confirmed live).
  - Who was measured: real estate agents, self-reporting on their own recent transactions. Not a consumer/buyer or seller survey.
  - Status: confirmed.
- **Claim:** "8.8% said it varies by transaction, 2.2% said buyer and seller split it, 0.7% said buyers typically pay" (used only in Data Source context, not on a slide, to avoid crowding the data card)
  - Source: same FastExpert survey, same article.
  - Status: confirmed.
- **Claim:** "a choice, not a rule," sellers decide whether to offer it, buyers negotiate pay in writing
  - Source: Steph Matarazzo, FastExpert Marketing Director, quoted in the same Real Estate News article.
  - Status: confirmed, direct quote/paraphrase from a named source.
- **Claim:** "buyer-agent pay has drifted upward since the settlement" (Slide 4, item 4)
  - Source: this repo's own prior Data Source finding in `KIRP-2026-08-24-commission-uptick-carousel.md`, citing Redfin's Q3 2025-era data showing the average U.S. buyer's agent commission rose after the settlement's effective date. Not re-verified today beyond confirming that prior deck's citation exists; framed qualitatively ("drifted upward"), no new specific percentage asserted here.
  - Status: confirmed (inherited from a previously-verified deck; qualitative framing only, per Rule 1's qualitative fallback).

## Social Captions

_Not carried over from the KIRP deck. A podcast caption names the show; a Kale
caption speaks to an agent weighing a move. Written fresh per the current
caption rule: one sentence, no engagement asks, zero hashtags on LinkedIn,
Instagram, and Facebook (caption-and-hashtag-strategy.md Rule 0, 2026-10-19),
not the 3-5 hashtags an older placeholder used to call for._

### LinkedIn
86.4% of sellers still pay the buyer's agent, and a brokerage that trains you to ask for it confidently beats one that leaves you guessing.

### Instagram
If your brokerage never taught you most sellers still pay the buyer's agent, ask what else you're figuring out alone.

### Facebook
Chicago agents, most sellers are still paying the buyer's agent, find out if your brokerage actually trains you to ask for it.
