---
lane: "news-repurpose"
carousel_for: "The mistake of quoting a buyer a stale rate or monthly-payment number instead of re-running it against this week's Fed-hike move to 7.23%, today's dont-make-this-mistake rotation slot, sourced from today's news brief (data/news-briefs/2026-12-12.md), News option 1"
hook_family: "pov-relatable"
slide_count: "5"
goal: "engagement"
theme: "light"
byline: "none"
series_mark: "KALE REALTY"
generated: "2026-12-12"
reskinned_from: "KIRP-2026-12-12-the-rate-you-quoted-last-month-carousel"
---

# Carousel: the rate you quoted last month

Today's two rotation slots, per `data/carousel-topic-rotation.json`: `dont-make-this-mistake`
(`last_used: 2026-12-09`) is the unambiguous oldest, built here. The second-oldest ties at
`last_used: 2026-12-10` between `stat` and `kirp-guest-tip`; this build resolved that tie to
`kirp-guest-tip` (companion deck: `KIRP-2026-12-12-what-ai-doesnt-know-carousel.md`), for the
reason explained in that file.

Sourced per Step 2(b): today's news brief (`data/news-briefs/2026-12-12.md`), News option 1, the
Fed rate hike. Did not build this as the "mistake" bank entries from the brief's Tip options,
because all three (pricing to the seller's number, not knowing neighborhood facts, skipping a
disclosure) have already run as carousels recently and would be a near-repeat: ST-0001 built
2026-11-21 (`KR-2026-11-21-overprice-listing-swap-carousel.md`), ST-0056 built 2026-09-24
(`KR-2026-09-24-neighborhood-knowledge-carousel.md`, same single banked angle, no second angle
exists in the bank for this entry), ST-0010 built 2026-10-09
(`KR-2026-10-09-skip-the-disclosure-carousel.md`). Checked the broader bank
(`python3 scripts/stupid_things.py pick --count 30 --stdout` logic applied by hand against
`data/stupid-things.json`) for any confirmed-receipt entry with a genuinely unused angle; every
entry that qualifies on paper (ST-0001, ST-0014, ST-0017, ST-0051, ST-0052, ST-0053, ST-0056,
ST-0057) has already been built into a carousel, and ST-0057's banked receipt is a known mismatch
(a new-agent survival stat, not a price-accuracy stat) that two prior carousels already declined
to use for that reason. The bank is fully mined for this format today.

Built the mistake fresh off the week's actual news instead: the Fed raised its benchmark rate a
quarter point Wednesday, and the 30-year fixed ticked up again. Re-verified by direct fetch
rather than trusting the brief's summary: fetched
`https://www.nar.realtor/news/real-estate-news/mortgage-rates-mostly-hold-steady-despite-fed-rate-hike`
today. Confirmed: the 30-year fixed-rate mortgage averaged 7.23% this week, up from 7.21% the
week before, per Freddie Mac's survey, quoted by Freddie Mac chief economist Sam Khater. A year
ago the same rate averaged 6.22%. Published by NAR (National Association of REALTORS), byline
Melissa Dittmann Tracey, dated 2026-12-10. Checked `scripts/carousels/*.md` for "6.22%," "Sam
Khater," and "Melissa Dittmann" first -- no prior hit, so this specific figure pairing is new to
this surface, even though the 16-year-sales-low story from the same news cycle has already run
(`KR-2026-11-17-sixteen-year-sales-low-carousel.md`).

**The one idea:** a buyer's budget moves every time the rate does, and the agent who quotes the
number they ran three weeks ago is handing the buyer a payment that no longer exists, right before
they see a house they can't actually afford at this week's rate.

Hook family `pov-relatable` (puts the viewer inside the exact moment the stale number gets caught),
differing from today's companion deck (`myth-bust`) and from the two most recently committed
carousel files before today (`KIRP-2026-12-11-the-hidden-raise-carousel.md`, `named-stakes`, and
`KIRP-2026-12-11-the-untracked-pipeline-carousel.md`, `swap-list`).

No `kirp_guest` field -- sourced from NAR and Freddie Mac, not a Keeping It Real guest. Reskins to
KR cleanly.

---

## SLIDE 1 -- HOOK
**Headline:**
The rate you quoted last month is gone.

**Subhead:**
Mortgage rates just moved again. So did your buyer's budget.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
You tell a buyer their payment. Three weeks later, that payment doesn't exist anymore.

**Subhead:**
They still remember your number. The lender doesn't use it anymore.

---

## SLIDE 3 -- THE TURN

**Headline:**
The Fed moved. The 30 year rate moved with it.

**Body:**
The Federal Reserve raised its benchmark rate a quarter point this week, and the 30-year fixed mortgage rate averaged 7.23 percent, up from 7.21 percent the week before, according to Freddie Mac's survey. A year ago that same rate averaged 6.22 percent. A buyer whose payment was run against last month's number is now looking at houses priced for a budget they don't have anymore, and nobody told them before the showing.

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
Before you show anything this week, do this

**Numbered list:**
1. **Call the lender before the showing, not after.** Get the buyer's payment re-run against this week's rate, not last month's.
2. **Tell the buyer the number changed before they see a house.** A smaller budget stated upfront beats a bigger one that falls apart at the offer.
3. **Rebuild the search criteria around the new number.** Don't keep showing last month's price range.
4. **Ask the lender if a rate buydown or lock makes sense right now.** That's the lender's call, but it's your job to raise it this week, not after an offer falls through.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
Requote the payment before you show the house, not after they fall for it.

**Subhead:**
The buyer forgives a smaller number. They don't forgive finding out at the offer table.

---

## Data Source

- **Claim:** "The 30-year fixed-rate mortgage averaged 7.23 percent this week, up from 7.21 percent the week before."
  - Source: National Association of REALTORS, "Mortgage Rates Mostly Hold Steady Despite Fed Rate Hike," by Melissa Dittmann Tracey, published 2026-12-10, citing Freddie Mac's Primary Mortgage Market Survey: https://www.nar.realtor/news/real-estate-news/mortgage-rates-mostly-hold-steady-despite-fed-rate-hike
  - Who was measured: Freddie Mac's weekly national survey of mortgage lenders.
  - Status: confirmed, verified via direct fetch today, 2026-12-12.
- **Claim:** "A year ago that same rate averaged 6.22 percent."
  - Source: same article, same Freddie Mac survey, year-over-year comparison.
  - Status: confirmed, verified via direct fetch today, 2026-12-12.
- **Claim:** "The Federal Reserve raised its benchmark rate a quarter point this week."
  - Source: same article.
  - Status: confirmed, verified via direct fetch today, 2026-12-12.
- No other percentage, dollar figure, or numeric claim appears anywhere in this deck.

## Social Captions

### LinkedIn
If your brokerage never trained you on requoting a buyer's payment the day rates move, that's worth asking about before the next rate change costs you a deal.

### Instagram
Rates moved to 7.23 percent this week, find out if your brokerage actually teaches you to requote a buyer's payment before the showing or leaves you guessing.

### Facebook
Chicago agents, mortgage rates just ticked up again, ask if your brokerage trains you to catch that before a buyer falls for a house they can't afford anymore.
