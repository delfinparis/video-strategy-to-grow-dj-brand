---
lane: "news-repurpose"
carousel_for: "NAR's 2026 Member Profile shows agents now name affordability, not inventory, as the top reason buyers stall; today's stat rotation slot, sourced from the 2026-12-12 news brief's stat-tip section (data/news-briefs/2026-12-12.md), re-verified by direct fetch"
hook_family: "named-stakes"
slide_count: "5"
goal: "engagement"
theme: "dark"
byline: "none"
series_mark: "KALE REALTY"
generated: "2026-12-13"
reskinned_from: "KIRP-2026-12-13-affordability-not-inventory-carousel"
---

# Carousel: affordability, not inventory

Today's two rotation slots, per `data/carousel-topic-rotation.json`: sorted by `last_used`,
`stat` (2026-12-10) is the unambiguous oldest. The second-oldest ties at `2026-12-11` between
`market-tip` and `do-this-dont-do-that`; this build resolves the tie to `market-tip` (companion
deck: `KIRP-2026-12-13-the-pipeline-you-stopped-working-carousel.md`).

Sourced per Step 2(b): no `data/news-briefs/2026-12-13.md` exists yet this morning, so this
pulls from yesterday's brief (`data/news-briefs/2026-12-12.md`), the "Today's stat tip"
section, which the brief itself marks as evergreen ("persists until you film it") and not yet
used in any carousel or script.

Re-verified at build time per Rule 1 rather than trusting the brief's one-line paraphrase:
fetched `https://www.housingwire.com/articles/nar-2026-member-profile-experience/` directly
today, 2026-12-13. The brief's framing ("Affordability is the top constraint keeping buyers
out of the market at 27%") overstates what the number measures, so this deck does not repeat
that framing. The actual figure: in NAR's 2026 Member Profile (based on 2025 transactions),
brokerage specialists were asked to name the single most important factor limiting their
clients from completing a purchase. Affordability led at 27 percent, well ahead of lack of
inventory at 12 percent and difficulty finding the right property at 11 percent. That is agents
reporting what they believe is stopping their clients, not a direct buyer survey, and the deck
is written to keep that distinction intact on every slide that touches the number.

**The one idea:** agents already know, by their own reporting, that the thing stalling most
buyers isn't thin inventory. It's the payment. The conversation agents lead with (more
showings, more search) doesn't match the constraint their own peers say is actually in the way.

Hook family `named-stakes` (a real, specific, sourced number carries the hook), differing from
today's companion deck (`swap-list`) and from the most recent carousel files committed before
today (`pov-relatable` and `myth-bust`, both 2026-12-12; `data-card`, also 2026-12-12).

No `kirp_guest` field -- sourced from NAR via HousingWire, not a Keeping It Real guest. Reskins
to KR cleanly.

---

## SLIDE 1 -- HOOK
**Headline:**
Agents say affordability, not inventory, stalls buyers.

**Subhead:**
Not what you'd guess. Here's what agents actually report.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
Only 12% of agents blame thin inventory. **27%** blame the payment.

**Subhead:**
More than double. The buyer isn't waiting on a new listing.

---

## SLIDE 3 -- THE TURN

**Headline:**
Agents already named the real blocker. Most still lead with search.

**Body:**
In NAR's 2026 Member Profile, brokerage specialists were asked to name the single biggest factor stopping their clients from completing a purchase. Affordability led by a wide margin at 27 percent, ahead of lack of inventory at 12 percent and difficulty finding the right property at 11 percent. Most buyer conversations still open with a search. The agents surveyed are telling you it should open with a budget.

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
Run the budget conversation before the search this week

**Numbered list:**
1. **Ask about the monthly payment before the list price.** The payment is the real constraint, the price is just the number attached to it.
2. **Get pre-approval re-run before every showing block.** A rate move changes what "affordable" means and the buyer usually hasn't noticed.
3. **Bring the lender into the second conversation, not the fifth.** Agents who loop in financing early stop touring houses nobody can actually close on.
4. **Ask which lever they'll actually move: price, location, or size.** That answer tells you which affordability problem you're solving, not a guess.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
Buyers aren't stuck because listings are thin. They're stuck on the number.

**Subhead:**
Fix the payment conversation and the showings start to matter again.

---

## Data Source

- **Claim:** "Affordability led by a wide margin at 27 percent, ahead of lack of inventory at 12 percent and difficulty finding the right property at 11 percent."
  - Source: NAR 2026 Member Profile (based on 2025 transactions and trends), as reported in "NAR 2026 Member Profile: What the data says about today's agent," HousingWire, published 2026-06-25: https://www.housingwire.com/articles/nar-2026-member-profile-experience/
  - Who was measured: brokerage specialists/agents responding to NAR's survey, naming the factor they believe most limits their own clients from completing a purchase. Not a direct survey of buyers.
  - Status: confirmed, verified via direct fetch today, 2026-12-13.
- No other percentage, dollar figure, or numeric claim appears anywhere in this deck.

## Social Captions

_Written fresh for Kale, per CLAUDE.md's 2026-10-19 caption rule (one sentence, no
hashtags on LinkedIn, Instagram, or Facebook), which supersedes the older 3-5 hashtag
convention this placeholder was written against._

### LinkedIn
If 27% of agents say affordability is what's actually stalling buyers, the budget talk belongs before the showing, not after.

### Instagram
Agents say affordability stalls buyers more than thin inventory does, run the payment conversation first.

### Facebook
Only 12% of agents blame inventory for a stalled buyer, 27% blame the payment, start there instead.
