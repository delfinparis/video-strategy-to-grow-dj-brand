---
lane: "evergreen"
carousel_for: "Freddie Mac's 30-year fixed mortgage rate rose to 7.25% in the last week of 2026, up from 7.21% the week before and from 6.15% a year earlier; what that costs a buyer on a typical loan"
hook_family: "named-stakes"
slide_count: "5"
goal: "engagement"
theme: "dark"
byline: "none"
series_mark: "KALE REALTY"
generated: "2027-01-02"
reskinned_from: "KIRP-2027-01-02-the-point-that-jumped-carousel"
---

# Carousel: the point that jumped

Today's rotation, per `data/carousel-topic-rotation.json`: `dont-make-this-mistake` is the
unambiguous oldest (`last_used: 2026-12-30`), built as the companion deck,
`KIRP-2027-01-02-the-guy-who-pays-your-agent-carousel.md`. The second-oldest ties at
`last_used: 2026-12-31` between `stat` and `do-this-dont-do-that`; `stat` wins the tie-break
(listed earlier in the rotation file's `topics` array, the convention recent builds have used),
built here.

Neither topic is `kirp-guest-tip` (already built yesterday, 2027-01-01), so both decks reskin
to KR directly. No guest photo, no `kirp_guest` flag.

Sourced live: Freddie Mac's weekly Primary Mortgage Market Survey, reported via the Associated
Press (published 2026-12-31, carried by ABC News and the Washington Times): the 30-year fixed
average rose to 7.25% from 7.21% the prior week, and was 6.15% one year earlier. Checked
`scripts/carousels/*.md` for "7.25" and "6.15" first -- no hits, this specific rate pair has
not run. The 27% affordability stat (NAR 2026 Member Profile) was avoided on purpose: it already
ran twice this week (`KR-2026-12-27-the-affordability-number-carousel.md`,
`KR-2026-12-31-agents-named-one-reason-carousel.md`). The Realtor.com four-week/eighteen-week
pricing stat and the Redfin 64-day figure were also avoided -- both ran yesterday
(`KIRP-2027-01-01-the-three-week-price-cut-carousel.md`).

**The one idea:** the rate itself is already a year-over-year story without any dressing up --
6.15% to 7.25% in twelve months. Slide 3 turns that percentage-point move into what it actually
costs a borrower, computed directly from the two rates (Rule 1 source type 3: math on real data,
shown in the Data Source section, not rounded past what the math gives).

Hook family `named-stakes` (the real number carries the hook), differing from both of yesterday's
KIRP decks (`one-tactic-breakdown` and `data-card`) and from the companion deck today
(`the-forbidden`).

---

## SLIDE 1 -- HOOK
**Headline:**
**6.15%.** Then **7.25%.** One year apart.

**Subhead:**
What Freddie Mac's own weekly survey says happened to the 30-year rate.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
A year ago the 30-year rate was **6.15%.** It closed out 2026 at **7.25%.**

**Subhead:**
Freddie Mac reported the move on December 31, 2026. Same loan amount, a different monthly number.

---

## SLIDE 3 -- THE TURN

**Headline:**
One point on paper. **$292 a month** in a buyer's budget.

**Body:**
On a $400,000, 30-year fixed loan, 6.15% runs about $2,437 a month in principal and interest.
7.25% runs about $2,729. That's roughly $292 more every month, close to $3,500 a year, for the
exact same house. A buyer who shopped a year ago and a buyer shopping today aren't weighing the
same decision anymore, even if the price tag on the listing hasn't moved at all.

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
What to walk a buyer through this week

**Numbered list:**
1. **Run the payment at today's rate before you run the search.** A pre-approval from three months ago is a different number now.
2. **Show the monthly gap, not just the rate gap.** "$292 a month" lands with a buyer. "1.1 percentage points" doesn't.
3. **Ask the lender about a rate buydown or seller credit up front.** It's a live conversation again at 7.25%, not a formality.
4. **Re-run the numbers every time the weekly survey updates.** A rate quote from last month is stale, not close enough.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
The house didn't get more expensive. The **loan** did.

**Subhead:**
Walk every buyer through the real monthly number before they fall for or out of a house on price alone.

---

## Data Source

- **"Freddie Mac's 30-year fixed average rose to 7.25% from 7.21% the prior week, and was 6.15%
  one year earlier":** Freddie Mac weekly Primary Mortgage Market Survey, reported via the
  Associated Press, published 2026-12-31 (carried by ABC News and the Washington Times). Who was
  measured: Freddie Mac's national weekly rate survey. Status: confirmed, verified directly
  against the AP wire text at build time ("rose to 7.25% from 7.21% last week, mortgage buyer
  Freddie Mac said Thursday"; "One year ago, the average rate was 6.15%").
- **"$292 more a month, close to $3,500 a year, on a $400,000, 30-year fixed loan":** Math
  performed on the confirmed rates above, standard amortization formula, principal and interest
  only (no taxes or insurance). At 6.15%: $2,436.91/month. At 7.25%: $2,728.71/month. Difference:
  $291.79/month, $3,501.51/year. Displayed rounded to $292/month and "close to $3,500 a year";
  exact unrounded figures kept here per Rule 1's math-shown requirement.
- **Fabrication audit:** the rate figures and the payment math are kept in separate sentences on
  slide 3 so the sourced rate and the computed payment are never presented as a single finding.
  No number is rounded past what the source or the math itself gives; the displayed $292 and
  $3,500 are explicitly flagged as rounded from the exact figures above.

## Social Captions

_Written fresh for Kale, not carried over from the KIRP deck. Framed at an agent weighing a
move, not a buyer. Zero hashtags on LinkedIn, Instagram, and Facebook per the current caption
rule (`docs/caption-and-hashtag-strategy.md` Rule 0, 2026-10-19). One sentence each, no em
dashes, no engagement ask._

### LinkedIn
Freddie Mac's own numbers show the 30-year rate jumped a full point in a year, which means every agent's buyers need a rerun on their pre-approval, not a reused script from last spring.

### Instagram
A rate that moved a full point in a year changes what every buyer in your pipeline can actually afford, whether anyone ran the new numbers or not.

### Facebook
If your brokerage hasn't updated its buyer scripts since rates were at 6.15%, your agents are negotiating off numbers that are a year and almost $300 a month out of date.
