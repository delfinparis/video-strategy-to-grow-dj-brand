---
lane: "evergreen"
carousel_for: "HousingWire's November 2026 new home sales report: sales fell to their lowest level since September 2022 even as the median new home price kept climbing, which is the gap where builder negotiating room actually lives"
hook_family: "data-card"
slide_count: "5"
goal: "engagement"
theme: "light"
byline: "none"
series_mark: "KALE REALTY"
generated: "2026-12-25"
reskinned_from: "KIRP-2026-12-25-the-new-home-sales-floor-carousel"
---

# Carousel: the new home sales floor

Today's two rotation slots, per `data/carousel-topic-rotation.json`: `do-this-dont-do-that`
is the unambiguous oldest (`last_used: 2026-12-22`), built as the companion deck,
`KIRP-2026-12-25-the-unlogged-lead-carousel.md`. The second-oldest ties at `last_used:
2026-12-23` between `stat` and `kirp-guest-tip`; `stat` wins the tie-break (listed first of
the two in the rotation file's `topics` array, same convention the 2026-12-24 deck used for
`market-tip` vs `do-this-dont-do-that`), built here.

Sourced per Step 2(b): no `data/news-briefs/2026-12-25.md` exists yet, so read yesterday's
(`2026-12-24.md`). Its full story list links a HousingWire piece, "New home sales tumble to
lowest level since 2022 as costs weigh heavily" (published 2026-12-23). Fetched the article
directly rather than building from the headline. It reports new home sales fell to a
seasonally adjusted annual rate of 562,000 in November, down 11.1% month over month and down
25.8% year over year, the lowest pace since September 2022, with year-to-date sales down 6.0%.
Inventory stood at 471,000 units, down 3.1% year over year, but months' supply rose to 10.1 (up
from 7.7 a year earlier) because sales fell faster than inventory did. The median new home
price was $411,800, up 5.9% from October and up 2.3% from a year earlier. Byline: HousingWire
Automation (AI-assisted, editor-reviewed before publication).

The evergreen stat bank (`data/news-briefs/stat-bank.json`) is gitignored generated state and
is not present in this cloud clone, so it was skipped per Step 2(c) in favor of this fresher,
directly-verified figure, same as yesterday's companion deck.

**The one idea:** sales cratering and months' supply nearly doubling year over year is the real
negotiating signal, not the still-rising median price. A builder sitting on 10.1 months of
unsold homes will deal on rate buydowns and upgrades even while holding the sticker price, and
an agent reading only the "prices are up" headline misses where the room actually is. Hook
family `data-card` (a number-led contrast structure), not used in the last several committed
files; differs from today's companion deck (`swap-list`) and from the two most recently
committed files before today (`KIRP-2026-12-24-the-price-flip-carousel.md`, `pattern-reveal`,
and `KIRP-2026-12-24-the-one-and-done-text-carousel.md`, `mirror`).

No `kirp_guest` field -- sourced from a news article, not a Keeping It Real guest tactic.
Reskins to KR cleanly.

---

## SLIDE 1 -- HOOK
**Headline:**
New home sales just hit a **four-year** low.

**Subhead:**
The price didn't drop. The leverage did, and it moved to the buyer.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
Builders just posted their slowest sales pace since 2022.

**Subhead:**
Their unsold inventory didn't shrink to match it. It's sitting there, waiting on a deal.

---

## SLIDE 3 -- THE TURN

**Headline:**
Sales cratered. The sticker price **didn't.**

**Body:**
New home sales fell to a seasonally adjusted 562,000 a year in November, down 11.1 percent
from October and down 25.8 percent from a year ago, the slowest pace since September 2022.
The median new home price still climbed to $411,800, up 5.9 percent from October. Builders
are not cutting the number on the sign. They're sitting on 471,000 unsold homes, which now
equals 10.1 months of supply at this slower pace, up from 7.7 months a year earlier. That gap
between falling sales and a still-rising price tag is where the real room to negotiate lives.

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
What to do with a new-construction buyer this month

**Numbered list:**
1. **Ask for the buydown before the discount.** Builders with 10.1 months of unsold supply
   will move on rate buydowns and upgrades faster than they'll touch the sticker price.
2. **Pull the builder's current incentive sheet before you set a resale strategy.** If your
   listing is competing with new construction nearby, you need their offer, not just their price.
3. **Quote the real number, not the headline.** Median new home price rose 5.9 percent month
   over month to $411,800. Tell a client "sales are down" and "price is down" and you'll be
   wrong about the second one.
4. **Track months' supply, not the sales count.** Supply moved from 7.7 to 10.1 months in a
   year. That's the number that tells you how much a builder actually needs this deal.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
Slow sales and a flat price are two different problems. Know which one you're negotiating.

**Subhead:**
The builder with 10.1 months of inventory needs the deal more than the price tag lets on.

---

## Data Source

- **Claim:** "New home sales fell to a seasonally adjusted annual rate of 562,000 in November
  2026, down 11.1% month over month and down 25.8% year over year, the lowest pace since
  September 2022."
  - Source: "New home sales tumble to lowest level since 2022 as costs weigh heavily,"
    HousingWire, published 2026-12-23.
    https://www.housingwire.com/articles/new-home-sales-november-2026-lowest-since-2022/
  - Who was measured: new single-family home sales (Census/HUD new residential sales series,
    as reported by HousingWire).
  - Status: confirmed, fetched directly.
- **Claim:** "Year-to-date new home sales are down 6.0%."
  - Source: same article.
  - Status: confirmed, fetched directly.
- **Claim:** "The median new home price was $411,800, up 5.9% from October and up 2.3% from a
  year earlier."
  - Source: same article.
  - Status: confirmed, fetched directly.
- **Claim:** "Inventory stood at 471,000 units, down 3.1% year over year, equal to 10.1 months
  of supply at the current sales pace, up from 7.7 months a year earlier."
  - Source: same article.
  - Status: confirmed, fetched directly.
- **Fabrication audit:** every number on this deck (562,000; 11.1%; 25.8%; 6.0%; $411,800;
  5.9%; 2.3%; 471,000; 3.1%; 10.1 months; 7.7 months) traces verbatim to the article above,
  fetched directly. No rounding beyond what the source itself reports, no invented figures.
  The slide 3 contrast ("sales cratered, price didn't") states two real figures from the same
  article side by side; it does not claim one caused the other.

## Social Captions

_Written fresh for Kale, not carried over from the KIRP deck. Zero hashtags on LinkedIn,
Instagram, and Facebook per the current caption rule (`docs/caption-and-hashtag-strategy.md`
Rule 0, 2026-10-19). One sentence each, no em dashes, no engagement ask._

### LinkedIn
New home sales just hit their slowest pace since 2022, and a brokerage worth staying at should already be retraining you on how to work a builder's incentive sheet instead of their price tag.

### Instagram
Builders are sitting on the most unsold inventory in years, find out if your brokerage is teaching you how to use that or just letting you find out the hard way.

### Facebook
Chicago agents, new construction buyers have more leverage right now than most headlines let on, ask your brokerage what it is actually giving you to work that angle.
