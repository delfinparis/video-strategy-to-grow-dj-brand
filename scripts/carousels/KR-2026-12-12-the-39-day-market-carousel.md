---
lane: "evergreen"
carousel_for: "A fresh KR-only topic, built because the companion KIRP deck for today's kirp-guest-tip slot (KIRP-2026-12-12-what-ai-doesnt-know-carousel.md, Kelsey Caputo) features a named guest and does not translate: reskin_kr.py exited 2. Sourced from today's news brief (data/news-briefs/2026-12-12.md), News option 2: NAR's November 2026 existing-home sales data."
hook_family: "data-card"
slide_count: "5"
goal: "engagement"
theme: "dark"
byline: "none"
series_mark: "KALE REALTY"
generated: "2026-12-12"
---

# Carousel: the 39 day market

This is the substitute KR deck required by Step 5 of the daily carousel engine: today's
`kirp-guest-tip` deck (`KIRP-2026-12-12-what-ai-doesnt-know-carousel.md`, Kelsey Caputo) carries
`kirp_guest: true` and `reskin_kr.py` correctly exited 2 rather than republishing a named guest's
own words under Kale's logo. This deck is authored fresh, on a different topic, so two KR decks
still ship today.

Sourced from today's news brief (`data/news-briefs/2026-12-12.md`), News option 2: NAR's November
2026 existing-home sales report. Re-verified at build time by fetching the coverage directly
rather than trusting the brief's summary: fetched
`https://themortgagereports.com/137422/existing-home-sales-november-2026` today. Confirmed:
existing-home sales fell 6.2% in November to a 3.49 million annual pace, the lowest level since
July 2010 (NAR's own release calls it a 16-year low), down 14.7% from a year earlier. Homes are
sitting a median of 39 days on the market. The national median sale price was $409,400, down 0.1%
year over year. Published by The Mortgage Reports, byline Alex Lange, dated 2026-12-10, citing
NAR's monthly report and NAR chief economist Lawrence Yun. Checked `scripts/carousels/*.md` for
"39 days," "3.49 million," and "$409,400" first -- no prior hit. A companion KIRP deck from
2026-11-17 covers the same broader sales-slowdown story (`sixteen-year-sales-low`) using
October's figures; this deck uses November's updated numbers and a different angle (the 39-day
leverage point for a seller pricing conversation, not the headline sales-volume number).

**The one idea:** a median 39 days on market is long enough that a buyer in this market has real
room to ask for a credit, a buydown, or a lower price, and the agent who raises that with the
seller first controls the negotiation instead of reacting to it.

Hook family `data-card` (the deck is built around one sourced number), differing from today's two
KIRP decks (`myth-bust` and `pov-relatable`) and from the two most recently committed carousel
files before today (`KIRP-2026-12-11-the-hidden-raise-carousel.md`, `named-stakes`, and
`KIRP-2026-12-11-the-untracked-pipeline-carousel.md`, `swap-list`).

---

## SLIDE 1 -- HOOK
**Headline:**
Homes are sitting 39 days now.

**Subhead:**
Existing home sales just hit their lowest level since 2010.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
The buyer sitting across the table has more leverage than they've had in years.

**Subhead:**
A seller who doesn't know that is about to lose the negotiation.

---

## SLIDE 3 -- THE TURN

**Headline:**
Sales hit a 16 year low. Days on market followed.

**Body:**
NAR's November 2026 data shows existing-home sales fell to a 3.49 million annual pace, the lowest level since July 2010, down 14.7% from a year earlier. Homes are sitting a median of 39 days on the market, and the national median price slipped 0.1% year over year to $409,400. That 39-day wait is room a buyer can use to ask for a closing-cost credit, a rate buydown, or a lower number, whether the seller planned for it or not.

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
Bring this to your next listing appointment

**Numbered list:**
1. **Tell the seller the 39-day number before the buyer brings it up.** They negotiate from strength when they already know the market's leverage point.
2. **Put a credit or buydown offer on the table at listing, not after 40 days of silence.** Getting ahead of it keeps the seller in control of the number.
3. **Price to this month's data, not spring's.** A 16-year sales low is not the week to test a high number.
4. **Call every seller whose home has already passed 39 days.** That listing needs a plan this week, not another open house.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
Bring the seller the 39-day number before the buyer does.

**Subhead:**
The agent who raises it first runs the negotiation. The one who doesn't reacts to it.

---

## Data Source

- **Claim:** "Existing-home sales fell to a 3.49 million annual pace, the lowest level since July 2010, down 14.7% from a year earlier."
  - Source: The Mortgage Reports, "Existing-Home Sales Hit Their Lowest Level Since 2010 as Prices Slip, NAR Says," by Alex Lange, published 2026-12-10, citing NAR's November 2026 monthly existing-home sales report: https://themortgagereports.com/137422/existing-home-sales-november-2026
  - Who was measured: closed existing-home sales nationwide, NAR's monthly survey.
  - Status: confirmed, verified via direct fetch today, 2026-12-12.
- **Claim:** "Homes are sitting a median of 39 days on the market."
  - Source: same article, same NAR report.
  - Status: confirmed, verified via direct fetch today, 2026-12-12.
- **Claim:** "The national median sale price was $409,400, down 0.1% year over year."
  - Source: same article, same NAR report.
  - Status: confirmed, verified via direct fetch today, 2026-12-12.
- No other percentage, dollar figure, or numeric claim appears anywhere in this deck.

## Social Captions

### LinkedIn
Homes are sitting a median of 39 days now, if your brokerage isn't teaching you to bring that number to the listing appointment before the buyer does, that's a gap worth asking about.

### Instagram
Existing home sales just hit their lowest level since 2010, a 39 day median wait means buyers have real leverage now, find out if your brokerage trains you to use that.

### Facebook
Chicago agents, home sales just hit a 16 year low and homes are sitting 39 days, ask if your brokerage actually teaches you to work that leverage for your sellers.
