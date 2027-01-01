---
lane: "evergreen"
carousel_for: "Redfin's November 2026 starter-home report: inventory up 4.4% to the highest November level since 2015, sales down 6.9%, and prices up just 0.3% year over year, the smallest gain in Redfin's records"
hook_family: "myth-bust"
slide_count: 5
goal: "engagement"
theme: "dark"
byline: "none"
series_mark: "KALE REALTY"
generated: "2027-01-01"
---

# Carousel: the starter-home math

`scripts/reskin_kr.py` returned exit 2 on
`scripts/carousels/KIRP-2027-01-01-the-20-second-video-text-carousel.md` because that deck
carries `kirp_guest: true` (Mike Klijanowicz's own tactic). Per the routine's Step 5, this is a
brand-new KR deck on a different topic instead of a forced reskin, so two KR decks still ship
today.

Checked against the day's two KIRP topics and the other KR deck
(`KR-2027-01-01-the-three-week-price-cut-carousel.md`) to avoid an accidental repeat: this deck
also checked against `KIRP-2026-12-30-the-thirty-days-after-closing-carousel.md` /
`KR-2026-12-30-the-thirty-days-after-closing-carousel.md`, which already built the "NAR 88% would
rehire their agent" angle from today's news brief's `ST-0014` receipt -- that angle is not reused
here.

Sourced by fetching the Redfin article in today's full story list directly
(`https://www.redfin.com/news/starter-home-report-november-2026/`, Redfin News, the three months
ending 2026-11-30), rather than a secondhand aggregator summary, per Rule 1.

**The one idea:** starter-home inventory just hit its highest November level since 2015 while
starter-home sales fell, and prices grew at the slowest pace Redfin has on record. That
combination is real negotiating leverage for a first-time buyer, and most of them don't know the
math changed. The payload is what to actually tell a first-time buyer this month.

Hook family `myth-bust` (busts the assumption that rising prices mean no room to negotiate),
differing from both of today's other built decks (`one-tactic-breakdown` and `data-card`).

---

## SLIDE 1 -- HOOK
**Headline:**
Starter-home buyers have more **power** now.

**Subhead:**
Redfin's own November numbers on price growth, sales, and inventory say so.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
Prices barely moved. That's the whole story.

**Subhead:**
Starter-home prices rose just 0.3% year over year this November, the smallest annual gain Redfin has recorded since it started tracking in 2014.

---

## SLIDE 3 -- THE TURN

**Headline:**
More homes. Fewer sales. That's **leverage.**

**Body:**
Starter-home inventory is up 4.4% year over year, the highest November level since 2015. Starter-home
sales fell 6.9% over the same stretch, the lowest November level since 2023. More homes sitting and
fewer buyers competing for them is exactly the leverage a first-time buyer needs to negotiate price,
credits, or repairs. Most first-time buyers have no idea the math changed. The agent who tells them
is the one who gets the call.

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
What to tell a first-time buyer this month

**Numbered list:**
1. **Show them the inventory number, not just the price.** More starter homes are sitting right now than any November since 2015.
2. **Ask for a credit before you ask for a discount.** With sales down and inventory up, a motivated seller will often cover repairs or closing costs before cutting the list price.
3. **Don't let "prices are still rising" scare them off.** The rise is 0.3% a year, the smallest gain on record, not the jumps they remember from a few years back.
4. **Move fast while the gap holds.** Inventory up and sales down at the same time is not the normal pattern, and it will not sit open forever.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
Tell them the math **changed.**

**Subhead:**
The buyer who knows this negotiates. The one who doesn't just waits.

---

## Social Captions

_Zero hashtags on LinkedIn, Instagram, and Facebook per the current caption rule
(`docs/caption-and-hashtag-strategy.md` Rule 0, 2026-10-19), one sentence each, no em dashes, no
engagement ask._

### LinkedIn
A brokerage that teaches you Redfin's own starter-home numbers is the reason you can tell a first-time buyer exactly why they have leverage right now.

### Instagram
Agents, if you didn't know starter-home inventory just hit its highest November level since 2015, your buyers don't know it either.

### Facebook
First-time buyers have more room to negotiate than they've had in years, and the agents who explain why are the ones who get hired.

---

## Data Source

Fetched directly from Redfin's own article, not a secondhand summary.

- **"Starter-home inventory is up 4.4% year over year, the highest November level since 2015":**
  Redfin News, "starter-home-report-november-2026," period: three months ending 2026-11-30. Who
  was measured: active starter-home listings (5th-35th percentile of sale price). Status:
  confirmed, fetched directly 2027-01-01.
- **"Starter-home sales fell 6.9% year over year, the lowest November level since 2023":** Redfin
  News, same article and period. Who was measured: closed starter-home sales. Status: confirmed,
  fetched directly 2027-01-01.
- **"Starter-home prices rose 0.3% year over year, the smallest annual gain in Redfin's records
  (back to 2014)":** Redfin News, same article, November 2026 median starter-home sale price of
  $260,908. Who was measured: closed starter-home sale prices. Status: confirmed, fetched
  directly 2027-01-01. The $260,908 figure itself is not used on any slide; only the 0.3% and
  the "smallest since 2014" framing are, both stated directly in the source.
- **Fabrication audit:** no number invented or rounded beyond how Redfin states it. The article
  also reports mid-priced and high-priced segment figures and an Austin, TX metro callout; none
  of those are used here, to keep the one idea to starter homes specifically.
