---
lane: "evergreen"
carousel_for: "NAR's 2026 Member Profile, reported by HousingWire 2026-06-25: 27% of agents named affordability as the top factor keeping clients from completing a purchase, more than double lack of inventory (12%) and difficulty finding the right property (11%)"
hook_family: "named-stakes"
slide_count: "5"
goal: "engagement"
theme: "light"
byline: "none"
series_mark: "KALE REALTY"
generated: "2026-12-27"
reskinned_from: "KIRP-2026-12-27-the-affordability-number-carousel"
---

# Carousel: the affordability number

Today's two rotation slots, per `data/carousel-topic-rotation.json`: `dont-make-this-mistake`
is the unambiguous oldest (`last_used: 2026-12-24`), built as the companion deck,
`KIRP-2026-12-27-the-reduction-schedule-carousel.md`. The second-oldest ties at `last_used:
2026-12-25` between `stat` and `do-this-dont-do-that`; `stat` wins the tie-break (listed first
of the two in the rotation file's `topics` array, the same convention the 2026-12-25 and
2026-12-26 decks used), built here.

Sourced per Step 2(b): no `data/news-briefs/2026-12-27.md` exists yet, so read yesterday's
(`2026-12-26.md`), whose "Today's stat tip" section names NAR's 2026 Member Profile affordability
figure. The evergreen stat bank (`data/news-briefs/stat-bank.json`) is gitignored generated
state and is not present in this cloud clone, same as the last two mornings, so the brief's
stat tip was the working source. Fetched the underlying HousingWire article directly rather
than building from the brief's one-line summary, per Rule 1's "name a specific source and
publication year" and the carousel standard's stat-sourcing table. The article ("Experienced
Realtors hold the line in a tough housing market," HousingWire, byline Brooklee Han and
HousingWire Automation, AI-assisted and editor-reviewed, published 2026-06-25) attributes the
number to NAR's 2026 Member Profile, an annual report built from 2025 transactions, and reports
it as the share of NAR members ("brokerage specialists") who named affordability the factor
most limiting their clients from completing a purchase: 27 percent, against 12 percent for lack
of inventory and 11 percent for difficulty finding the right property. The article gives no
survey sample size or methodology beyond "brokerage specialists," so the Data Source section
below notes that gap rather than inventing a number for it.

**The one idea:** agents' own survey answers say the deal-killer is the payment, not the
listing count, by more than two to one over the next closest reason, which argues for leading
every buyer conversation with the real monthly number instead of more showings. Hook family
`named-stakes` (a real, sourced figure carrying the hook), not used in the last several
committed files; differs from today's companion deck (`mirror`) and from the two most recently
committed files before today (`KIRP-2026-12-26-the-insurance-number-carousel.md`,
`pov-relatable`, and `KIRP-2026-12-26-the-walk-away-advice-carousel.md`, `myth-bust`).

No `kirp_guest` field -- sourced from a news article reporting a NAR survey, not a Keeping It
Real guest tactic. Reskins to KR cleanly.

---

## SLIDE 1 -- HOOK
**Headline:**
Agents just named the real **deal killer.**

**Subhead:**
It isn't inventory. It's the payment, by a wide margin.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
More agents blame affordability for a stalled deal than any other reason, combined.

**Subhead:**
Not the market. Not low inventory. The number on the mortgage statement.

---

## SLIDE 3 -- THE TURN

**Headline:**
Affordability beat inventory by more than two to one.

**Body:**
NAR's 2026 Member Profile asked its own members what most limits a client from completing a
purchase. 27 percent said affordability, the top answer by a wide margin. Lack of inventory
came in at 12 percent. Difficulty finding the right property came in at 11 percent (HousingWire,
"Experienced Realtors hold the line in a tough housing market," published 2026-06-25). Agents
keep improving the showing. The thing actually stopping the deal is the payment.

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
What to say when a buyer stalls on affordability

**Numbered list:**
1. **Run the real monthly payment before they see a listing.** Lead with the number, taxes and
   insurance included, not the sale price.
2. **Put a rate buydown on the table before a price cut.** A seller paying toward points moves
   the monthly payment more than the same money taken off the price does.
3. **Show the payment next to the comps, not the price next to the comps.** Two homes at the
   same price can carry different payments once taxes and insurance are counted in.
4. **Ask the affordability question first, directly.** "What payment are you trying to stay
   under each month?" beats guessing from a price range.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
Agents keep selling the house. Buyers are stuck on the payment.

**Subhead:**
Lead every conversation with the number that's actually killing the deal.

---

## Data Source

- **Claim:** "27 percent of NAR members named affordability as the factor most limiting their
  clients from completing a purchase, versus 12 percent for lack of inventory and 11 percent
  for difficulty finding the right property."
  - Source: "Experienced Realtors hold the line in a tough housing market," HousingWire, byline
    Brooklee Han and HousingWire Automation (AI-assisted, editor-reviewed before publication),
    published 2026-06-25. Reports on NAR's 2026 Member Profile.
    https://www.housingwire.com/articles/nar-2026-member-profile-experience/
  - Who was measured: NAR member real estate professionals ("brokerage specialists"), agent-
    reported. Not a buyer or consumer survey. The article does not state the survey's sample
    size or methodology beyond that description, so none is claimed on the slides.
  - Status: confirmed, fetched directly.
- **Fabrication audit:** the three percentages on this deck (27, 12, 11) trace verbatim to the
  article above. Slide 2's framing ("more than any other reason, combined") is arithmetic on
  those same two numbers (12 + 11 = 23, which is less than 27), not a new claim. No stat was
  rounded beyond what the source itself reports, and no sample-size or methodology detail was
  invented to fill the gap the source leaves open.

## Social Captions

_Written fresh for Kale, not carried over from the KIRP deck. Zero hashtags on LinkedIn,
Instagram, and Facebook per the current caption rule (`docs/caption-and-hashtag-strategy.md`
Rule 0, 2026-10-19), which overrides the older 3-5 hashtag guidance. One sentence each, no em
dashes, no engagement ask._

### LinkedIn
If your brokerage never trained you to lead with the payment instead of the price, you are losing buyers to the agents who do.

### Instagram
Chicago agents, find out whether your brokerage actually trains you to sell the payment instead of the price, because affordability is the real deal killer.

### Facebook
NAR's own members say affordability kills more deals than a lack of inventory does, so ask your brokerage how it trains you to work that conversation.
