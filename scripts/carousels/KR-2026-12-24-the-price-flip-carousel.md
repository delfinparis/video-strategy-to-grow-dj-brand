---
lane: "evergreen"
carousel_for: "Redfin's November 2026 Home Price Index: U.S. home prices fell 0.1% month over month, the first monthly decline in more than a year, while mortgage rates climbed to 7.2% and inventory hit its highest point since 2020 -- the tactic is to stop pricing and negotiating like it's still a tight seller's market"
hook_family: "pattern-reveal"
slide_count: "5"
goal: "engagement"
theme: "dark"
byline: "none"
series_mark: "KALE REALTY"
generated: "2026-12-24"
reskinned_from: "KIRP-2026-12-24-the-price-flip-carousel"
---

# Carousel: the price flip

Today's two rotation slots, per `data/carousel-topic-rotation.json`: `dont-make-this-mistake`
is the unambiguous oldest (`last_used: 2026-12-21`), built as the companion deck,
`KIRP-2026-12-24-the-one-and-done-text-carousel.md`. The second-oldest ties at
`last_used: 2026-12-22` between `market-tip` and `do-this-dont-do-that`; `market-tip` wins the
tie-break (listed first of the two in the rotation file's `topics` array), built here.

Sourced per Step 2(b): no `data/news-briefs/2026-12-24.md` exists yet, so read yesterday's
(`2026-12-23.md`). Its "today's stat tip" slot (the 27% affordability figure) already ran as
this lane's deck two days ago (`KIRP-2026-12-23-the-affordability-blocker-carousel.md`), so
building the same figure again would repeat an angle. The brief's full story list links a
Redfin News piece, "U.S. Home Prices Slipped 0.1% in November, First Monthly Decline in More
Than a Year" (dated 2026-12-22 in the story list), a genuinely different market signal from
anything already built this week. Fetched the article directly rather than building from the
headline: published 2026-12-22, byline Dian Zhang, Redfin senior data reporter. It reports
U.S. home prices fell 0.1% month over month in November on a seasonally adjusted basis (the
first such monthly decline in over a year) while still up 2.9% year over year; the average
30-year mortgage rate was 7.2% in November, up from 6.24% a year earlier; home sales fell 13.1%
year over year; inventory is higher than any point since 2020; and a record share of sellers
are already cutting their asking price. Redfin's principal economist, Sheharyar Bokhari, is
quoted that buyers now "have the upper hand." The evergreen stat bank
(`data/news-briefs/stat-bank.json`) is gitignored generated state and is not present in this
cloud clone, so it was skipped per Step 2(c) in favor of this fresher, directly-verified figure.

**The one idea:** the market just tipped from a seller's-market script to a buyer's-market one,
and the agents still pricing and negotiating off last year's comps and last year's rate
environment are the ones who will lose the listing or the deal to someone who adjusted first.
Hook family `pattern-reveal` (the Rule 3 contrast structure promoted to the first line), not
used in the last several committed files; differs from today's companion deck (`mirror`) and
from the two most recently committed files before today
(`KIRP-2026-12-23-the-affordability-blocker-carousel.md`, `data-card`, and
`KIRP-2026-12-23-the-coin-flip-referral-carousel.md`, `one-tactic-breakdown`).

No `kirp_guest` field -- sourced from a news article, not a Keeping It Real guest tactic.
Reskins to KR cleanly.

---

## SLIDE 1 -- HOOK
**Headline:**
Prices just dropped. **First** drop in a year.

**Subhead:**
Rates hit 7.2 percent, and buyers just got the leverage sellers had all year.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
Most agents are still pricing like it's a seller's market.

**Subhead:**
November's numbers say that market is already gone.

---

## SLIDE 3 -- THE TURN

**Headline:**
The market didn't crash. It **flipped.**

**Body:**
U.S. home prices dipped 0.1 percent in November, the first monthly drop in more than a year.
They are still up 2.9 percent from a year ago, so this isn't a crash, it's a stall. Mortgage
rates climbed to 7.2 percent, up from 6.24 percent the year before, and home sales fell
13.1 percent year over year as buyers pulled back. Inventory is higher than any point since
2020, and a record share of sellers are already cutting their price before anyone asks them to.

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
What to do differently this month

**Numbered list:**
1. **Price to what's selling now, not last year's comps.** A comp from a 6 percent-rate market
   doesn't hold up at 7.2 percent.
2. **Tell sellers a concession is normal, not a loss.** A record share of sellers are already
   cutting price. A planned concession beats a surprise one at the inspection table.
3. **Tell buyers they have room to negotiate.** More homes are on the market than at any point
   since 2020. Use that leverage for them before someone else does.
4. **Run the new rate math with every buyer, early.** At 7.2 percent their budget moved. Do the
   math before they fall for a house they can no longer actually afford.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
Price for the market you're in, not the one you remember.

**Subhead:**
The agents who adjust this month keep the client. The ones who don't lose it to someone who did.

---

## Data Source

- **Claim:** "U.S. home prices fell 0.1% month over month in November 2026, seasonally adjusted,
  the first monthly decline in more than a year."
  - Source: "U.S. Home Prices Slipped 0.1% in November, First Monthly Decline in More Than a
    Year," Redfin News, published 2026-12-22, byline Dian Zhang.
    https://www.redfin.com/news/home-price-index-november-2026/
  - Who was measured: national home sale prices (Redfin Home Price Index).
  - Status: confirmed, fetched directly.
- **Claim:** "Prices rose 2.9% from a year earlier in November."
  - Source: same article.
  - Status: confirmed, fetched directly.
- **Claim:** "The average 30-year fixed mortgage rate was 7.2% in November, up from 6.24% a year
  earlier."
  - Source: same article.
  - Status: confirmed, fetched directly.
- **Claim:** "Home sales fell 13.1% year over year."
  - Source: same article.
  - Status: confirmed, fetched directly.
- **Claim:** "Inventory is higher than any point since 2020" and "a record share of sellers are
  cutting their asking price."
  - Source: same article, attributed to Redfin Principal Economist Sheharyar Bokhari.
  - Status: confirmed, fetched directly; presented qualitatively as stated, no specific share
    percentage was given in the article so none is invented here.
- **Fabrication audit:** every number on this deck (0.1%, 2.9%, 7.2%, 6.24%, 13.1%) traces
  verbatim to the article above, fetched directly rather than taken from the brief's paraphrase.
  No rounding, no invented figures.

## Social Captions

_Written fresh for Kale, not carried over from the KIRP deck. Zero hashtags on LinkedIn,
Instagram, and Facebook per the current caption rule (`docs/caption-and-hashtag-strategy.md`
Rule 0, 2026-10-19). One sentence each, no em dashes, no engagement ask._

### LinkedIn
Prices just posted their first monthly drop in over a year, so ask whether your brokerage actually trained you to reprice and renegotiate for this market.

### Instagram
Rates at 7.2 percent and prices already stalling, if your brokerage has not retooled your pricing script for this, that gap is on them.

### Facebook
Chicago agents, the market just flipped toward buyers, find out if your brokerage is giving you anything new to work with.
