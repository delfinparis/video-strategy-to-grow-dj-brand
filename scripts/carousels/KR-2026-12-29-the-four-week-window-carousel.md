---
lane: "evergreen"
carousel_for: "Realtor.com: homes going under contract around four weeks sell 1.8% above the monthly average relative to asking; homes still on market at 18 weeks close 1.3% below it"
hook_family: "named-stakes"
slide_count: 5
goal: "engagement"
theme: "light"
byline: "none"
series_mark: "KALE REALTY"
generated: "2026-12-29"
---

# Carousel: the four-week window

The KIRP guest-tip deck built today (`KIRP-2026-12-29-dont-tell-me-im-right-carousel.md`) is
flagged `kirp_guest: true` and does not translate to KR (`reskin_kr.py` exits 2, confirmed).
Per Step 5 of the daily routine, this is the fresh KR-only deck authored in its place so two KR
decks still ship today, on a different topic from the Fannie/Freddie deck already reskinned
(`KR-2026-12-29-the-deductible-nobody-reads-carousel.md`).

Sourced per Step 2(b)/2(c): the stat also appears as the sourced receipt for ST-0001 in
yesterday's news brief (`data/news-briefs/2026-12-28.md`), but per the "re-verify every stat at
build time" rule it was pulled directly from the primary source rather than copied from the
brief:

"By Week Four, Your Listing Is Either Getting Offers or Price Cuts," Realtor.com press release
via PR Newswire, published 2026-06-11, quoting Joel Berner, senior economist at Realtor.com.
Confirmed by direct fetch: homes that go under contract around the four-week mark close "1.8%
more relative to asking price than the average home sold in the same period" (1.8 percentage
points above the monthly average for comparable homes), while homes still on the market at 18
weeks "close 1.3% below expectations" (1.3 percentage points below the monthly average).

**The one idea:** the first price an agent sets is not a negotiating opener. It is the single
biggest lever on which side of a real, measured gap the seller lands on. Pricing to win the
listing appointment instead of to the comps is the practice this deck argues against.

Hook family `named-stakes` (a real, sourced number driving the hook), differing from both of
today's KIRP decks (`myth-bust`, `data-card`) and from the two most recently committed files
before today (`one-tactic-breakdown`, `swap-list`).

`lane: "evergreen"`, `byline: "none"`, `series_mark: "KALE REALTY"` set per the daily-carousel-
engine's KR-deck convention, since this ships from Kale's own pages with no personal byline.

---

## SLIDE 1 -- HOOK
**Headline:**
The price you pick decides the **discount.**

**Subhead:**
Homes that sell fast beat the market. Homes that sit pay for it.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
A home that sells in four weeks beats the market average.

**Subhead:**
One still sitting at eighteen weeks sells below it, and the gap is real money.

---

## SLIDE 3 -- THE TURN

**Headline:**
1.8 percent up. 1.3 percent **down.**

**Body:**
Realtor.com found that homes going under contract around the four-week mark closed about 1.8
percent above the typical monthly sale price relative to asking, while homes still sitting at
eighteen weeks closed about 1.3 percent below it (Realtor.com, senior economist Joel Berner,
published 2026-06-11). The first price you set is not a starting offer. It is the thing that
decides which side of that gap your seller lands on.

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
What to do before you take the listing

**Numbered list:**
1. **Price to the comps, not to the appointment.** A number built to win the listing presentation is a number built to sit.
2. **Write the reduction schedule into the listing agreement on day one.** A cut on a plan reads as strategy. A cut after a month of silence reads as panic.
3. **Set the first price check inside two weeks.** The four-week window is the one that pays, not the one that gets padded.
4. **Tell the seller the real number before someone else does.** A seller who hears it from you trusts the plan more than one who hears it from a stale listing.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
The house doesn't get a second first **price.**

**Subhead:**
Set it right and the market pays you for it.

---

## Social Captions

_Written fresh for Kale. Zero hashtags on LinkedIn, Instagram, and Facebook per the current
caption rule (`docs/caption-and-hashtag-strategy.md` Rule 0, 2026-10-19). One sentence each, no
em dashes, no engagement ask, aimed at an agent weighing whether their brokerage actually
trains them on pricing strategy._

### LinkedIn
Homes that sell inside four weeks close above the market average and homes still sitting at eighteen weeks close below it, so the first price call is the whole game.

### Instagram
Chicago agents, the price you set in week one is deciding whether your seller beats the market or pays for sitting on it.

### Facebook
New Realtor.com data says homes that sell fast beat the market average while homes that sit for months pay a real discount, which makes your first price call the most important one you make.

---

## Data Source

- **Claim:** "Homes that go under contract around the four-week mark close about 1.8 percent
  above the monthly average sale price relative to asking, while homes still on market at
  eighteen weeks close about 1.3 percent below it."
  - Source: "By Week Four, Your Listing Is Either Getting Offers or Price Cuts," Realtor.com
    press release distributed via PR Newswire, published 2026-06-11, Austin, Texas. Quoting
    Joel Berner, senior economist, Realtor.com.
    https://www.prnewswire.com/news-releases/by-week-four-your-listing-is-either-getting-offers-or-price-cuts-302797293.html
  - Who was measured: closed home sales, Realtor.com's own listing and transaction data. Not a
    consumer or agent survey.
  - Status: confirmed, fetched directly 2026-12-29 (re-verified rather than copied from
    `data/news-briefs/2026-12-28.md`, where the same figures appear as the receipt for
    ST-0001).
- **Fabrication audit:** both percentages are quoted exactly as the press release states them.
  No figure was rounded, and the two numbers are not combined into a single implied spread
  beyond what the release itself frames as "more than 3 percentage points" apart.
