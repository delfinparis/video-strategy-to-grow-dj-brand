---
lane: "evergreen"
carousel_for: "NAR's 2026 Member Profile (27% of brokerage specialists name affordability the top factor keeping buyers from closing): the fresh KR topic for the slot the guest deck couldn't translate -- work the payment, not just the price"
hook_family: "myth-bust"
slide_count: 5
goal: "engagement"
generated: "2026-12-20"
theme: "dark"
byline: "none"
series_mark: "KALE REALTY"
---

# Carousel: the payment, not the price

This is the fresh KR-only deck required by Step 5 of the daily carousel engine: today's
`kirp-guest-tip` KIRP deck (`KIRP-2026-12-20-the-seven-minute-plan-carousel.md`) features a
named guest and does not translate (`reskin_kr.py` exit 2). Per the engine's rule, this deck is
authored net-new on a different topic rather than forced through the reskin, so two KR decks
still ship today. The companion KIRP/KR pair for the other rotation slot
(`market-tip`/the twenty-percent-market deck) carries its own topic; this deck does not repeat
it.

Sourced per Step 2(b): today's news brief (`data/news-briefs/2026-12-19.md`) carries the
evergreen stat tip -- NAR's 2026 Member Profile, 27% of brokerage specialists naming
affordability the single largest factor keeping clients from completing a purchase. Fetched the
live HousingWire article directly today and confirmed the figure: "Housing affordability again
led by a wide margin at 27%," among brokerage specialists surveyed, well ahead of any other
listed factor. The evergreen stat bank (`data/news-briefs/stat-bank.json`) is not present in
this clone (gitignored generated state), so this deck sources from the news brief per the
Step 2 fallback order instead.

**The one idea:** a buyer who says a home is too expensive is usually describing a monthly
payment problem, not a sticker-price problem, and the fix is to bring the lender and payment
math into the conversation before touching the listing price.

Hook family `myth-bust` (the stated objection isn't the real one), differing from both of
today's other decks (`one-tactic-breakdown`, `named-stakes`) and from the two most recent
carousel files committed before today (`KIRP-2026-12-19-the-contract-gap-carousel.md`,
`data-card`; `KIRP-2026-12-19-the-fake-zoom-invite-carousel.md`, `swap-list`).

`byline: "none"` and `series_mark: "KALE REALTY"` set per the carousel standard, since this is a
KR-native deck, not a reskin, and should never fall back to a D.J. Paris byline on slide 1.

---

## SLIDE 1 -- HOOK
**Headline:**
That buyer doesn't have a price objection.

**Subhead:**
27 percent of brokers say affordability, not price, is the real reason buyers walk.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
Agents keep cutting price to save a deal that was never about price.

**Subhead:**
Affordability is the single biggest reason brokers say a buyer doesn't close, not the listing number.

---

## SLIDE 3 -- THE TURN

**Headline:**
Price objections are usually affordability objections wearing a disguise.

**Body:**
In NAR's 2026 Member Profile, brokerage specialists named housing affordability the single
biggest factor keeping potential clients from completing a purchase, at 27 percent, well ahead
of any other factor they were asked about. **A buyer who says the price is too high is usually
telling you the monthly payment doesn't work, not that the number on the sign is wrong.**

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
Work the payment, not just the price

**Numbered list:**
1. **Ask about the monthly number before you touch the listing price.** A rate buydown or extra
   points can fix what a markdown never will.
2. **Bring the lender into the conversation early, not after the offer stalls.** Let them run
   real buydown and closing-cost-credit scenarios on this specific house.
3. **Quote payment, not just price, in every listing conversation.** "This is $2,650 a month at
   today's rate" moves a stuck buyer further than another price cut.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
The next buyer who says it's too expensive might just need a different payment, not a different price.

**Subhead:**
Ask about affordability before you touch the listing price.

---

## Data Source

- 27% of brokerage specialists surveyed named housing affordability the single largest factor
  limiting clients from completing a purchase, ahead of every other listed factor.
  - Source: Brooklee Han and HousingWire Automation, NAR 2026 Member Profile coverage,
    HousingWire, published 2026-06-25, https://www.housingwire.com/articles/nar-2026-member-profile-experience/
  - Status: confirmed, verified directly against the live article today (2026-12-20).

## Social Captions

### LinkedIn
27 percent of brokers say affordability, not price, is the real reason buyers walk, so quote the monthly payment before you touch the listing price.

### Instagram
If a buyer says it's too expensive they usually mean the payment, not the price, so talk payment first.

### Facebook
Chicago agents, most stalled buyers have an affordability problem, not a price problem, bring the lender in before you cut the price.
