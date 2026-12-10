---
lane: "evergreen"
carousel_for: "A fresh KR-only topic, built because the companion KIRP deck for today's kirp-guest-tip slot (KIRP-2026-12-10-not-the-best-comp-carousel.md, Allison Zimmerman) features a named guest and does not translate: reskin_kr.py exited 2. Sourced from Redfin's November 2026 housing data, News option 1 in today's brief (data/news-briefs/2026-12-10.md)."
hook_family: "named-stakes"
slide_count: 5
goal: "engagement"
theme: "dark"
byline: "none"
series_mark: "KALE REALTY"
generated: "2026-12-10"
---

# Carousel: the three-year streak

This is the substitute KR deck required by Step 5 of the daily carousel engine: today's
`kirp-guest-tip` deck (`KIRP-2026-12-10-not-the-best-comp-carousel.md`, Allison Zimmerman)
carries `kirp_guest: true` and `reskin_kr.py` correctly exited 2 rather than republishing a
named guest's own client-conversation script under Kale's logo. This deck is authored fresh, on
a different topic, so two KR decks still ship today.

Sourced from today's news brief (`data/news-briefs/2026-12-10.md`), News option 1: Redfin's
November 2026 data. Re-verified at build time by fetching the Redfin article directly rather
than trusting the brief's summary. Confirmed: closed home sales fell to their lowest level
since 2012 (260,668 homes sold, down 13.1% year over year); pending sales hit their lowest level
since 2013 excluding April 2020; and the median U.S. home price was $383,647, a 0.9% decline
year over year, which the article calls the first annual price decline in more than three years.
Published by Redfin ("Home Prices Slip as Sales Fall to Lowest Level in Over a Decade"),
byline Dana Anderson, quoting Redfin head of economics Chen Zhao, 2026-12-08. Checked
`scripts/carousels/*.md` for "redfin.com/news/home-prices-sales-slip," "lowest level since
2012," and "first annual price decline" first -- no prior hit. A separate deck
(`KR-2026-10-20-builder-confidence-2012-low-carousel.md`) also mentions "2012" but is about
homebuilder confidence, an unrelated stat from a different source.

**The one idea:** sales volume at a 2012 low and the first annual price decline in three-plus
years together mean the buyers who have been sitting out all year just got the exact signal
they said they were waiting for, and the agent who calls them about it first wins the
appointment.

Hook family `named-stakes` (the deck is built on one named, dated data release), differing from
today's two KIRP decks (`one-tactic-breakdown` and `data-card`) and from the two most recently
committed carousel files before today (`KIRP-2026-12-09-the-credit-not-the-cut-carousel.md`,
`myth-bust`, and `KIRP-2026-12-09-the-smaller-check-carousel.md`, `mirror`).

---

## SLIDE 1 -- HOOK
**Headline:**
Home prices just broke a 3 year streak.

**Subhead:**
November sales fell to their lowest level since 2012.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
The buyer who's been waiting all year just got their moment.

**Subhead:**
Prices fell year over year for the first time in more than three years.

---

## SLIDE 3 -- THE TURN

**Headline:**
Sales hit a 2012 low. Prices followed.

**Body:**
Redfin's November 2026 data shows closed home sales fell to their lowest level since 2012, down 13.1% year over year. The median U.S. home price dropped 0.9% year over year, the first annual decline in more than three years. Low competition and a price pullback arriving together make this the best buyer window most agents working today have ever seen.

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
What to do with this data this week

**Numbered list:**
1. **Call every buyer who went quiet this year.** "Sales just hit a 2012 low and prices dipped for the first time since 2023. This is the window you said you were waiting for."
2. **Bring sellers the current comp, not last spring's.** Price expectations set before November's data are already out of date.
3. **Lead the appointment with the data, not a feeling.** The agent who can say exactly what happened in November wins the listing over the one guessing.
4. **Set a 30 day follow-up with every buyer still on the fence.** This window doesn't stay open forever.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
The buyers who've been waiting just got their window.

**Subhead:**
Be the agent who called them about it, not the one they found out from someone else.

---

## Data Source

- **Claim:** "Closed home sales fell to their lowest level since 2012, down 13.1% year over year."
  - Source: Redfin, "Home Prices Slip as Sales Fall to Lowest Level in Over a Decade," by Dana Anderson, published 2026-12-08: https://www.redfin.com/news/home-prices-sales-slip/
  - Status: confirmed, verified via direct fetch today, 2026-12-10.
- **Claim:** "The median U.S. home price dropped 0.9% year over year, the first annual decline in more than three years."
  - Source: same Redfin article. Median sale price $383,647 in November 2026.
  - Status: confirmed, verified via direct fetch today, 2026-12-10.
- No other percentage, dollar figure, or numeric claim appears anywhere in this deck. The
  article's pending-sales and existing-home-sales figures are deliberately left out to keep the
  deck to the two cleanest numbers, per Rule 1.3.

## Social Captions

### LinkedIn
If your brokerage hasn't shown you how to use a 2012-low sales report to reopen a stalled buyer conversation, that's a gap worth asking about.

### Instagram
Home sales just hit their lowest level since 2012, and the buyers who've been waiting all year are the easiest calls you'll make this week.

### Facebook
Chicago agents, prices just fell year over year for the first time since 2023, find out if your brokerage actually trains you to use data like this in a listing appointment.
