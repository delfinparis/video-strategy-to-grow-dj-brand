---
lane: "evergreen"
carousel_for: "The net sheet mistake: showing a seller one take-home number when about two-thirds of sellers end up covering some or all of the buyer's closing costs, from STUPID-033 (scripts/stupid-things/STUPID-033-leaving-buyer-closing-costs-off-the-net-sheet.md)"
hook_family: "mirror"
slide_count: "5"
goal: "engagement"
theme: "dark"
byline: "none"
series_mark: "KALE REALTY"
generated: "2026-12-09"
reskinned_from: "KIRP-2026-12-09-the-smaller-check-carousel"
---

# Carousel: the smaller check

Today's two rotation slots, per `data/carousel-topic-rotation.json`: `dont-make-this-mistake`
is the unambiguous oldest (`last_used: 2026-12-06`), built here. The second-oldest ties at
`last_used: 2026-12-07` between `market-tip` and `kirp-guest-tip`; `market-tip` wins the
tie-break (listed first of the two in the rotation file's `topics` array), the same
array-order convention this engine's prior builds have used (e.g.
`KIRP-2026-10-11-the-week-before-closing-silence-carousel.md`), built as the companion deck,
`KIRP-2026-12-09-the-credit-not-the-cut-carousel.md`. `kirp-guest-tip` stays banked; before
settling on the tie-break I ran `scripts/kirp_source.py`, which returned a usable fresh episode
(Kelsey Caputo, `2026-07-28_item8538`), but reverted that side effect in
`data/kirp-carousel-state.json` once the array-order convention resolved the tie the other way,
so her episode stays available for the day it's actually picked.

Sourced per Step 2(b)/(d): today's news brief (`data/news-briefs/2026-12-08.md`) carries three
Realtor Tips options, but all three are already spent on this surface -- ST-0001 (overpricing)
ran as `KIRP-2026-10-07-win-the-appointment-carousel.md`, ST-0014 (disappearing after closing)
overlaps with `KIRP-2026-10-08-only-call-when-you-need-something-carousel.md`, and ST-0017
(vanishing before closing) has already run twice (`KIRP-2026-10-11-...` and
`KIRP-2026-10-31-vanishing-before-closing-carousel.md`). No `stat-bank.json` exists in this
checkout. Fell to Step 2(d): `scripts/stupid-things/STUPID-033-leaving-buyer-closing-costs-off-the-net-sheet.md`,
a walk-and-talk script in the repo, status `draft`, not yet posted or carouselized (checked
`scripts/carousels/*.md` for "net sheet," "closing costs," and "ST-0033" first -- no prior hit).

Re-verified the spoken stat at build time rather than trusting the script's Data Source block:
fetched Zillow's press release directly today. It confirms "About two-thirds of sellers covered
some or all of the buyer's closing costs" (Zillow, Dec. 30, 2025). The script's paired
Realtor.com concession-survey stat is left out of this deck entirely -- one sourced number, said
once, per Rule 1.3.

**The one idea:** a seller's take-home estimate that shows only one number plans around a check
that about two-thirds of sellers never actually get, because they end up covering some of the
buyer's closing costs. The fix is structural, not emotional: show two numbers at the listing
appointment and tell the seller to plan on the smaller one. Hook family `mirror` (the deck
reflects the listing agent's own habit -- one number on the estimate -- back at them), last used
`KIRP-2026-12-01-the-silence-before-closing-carousel.md`; differs from today's companion
(`myth-bust`) and from the two most recently committed files before today
(`KIRP-2026-12-08-the-choice-not-a-rule-carousel.md`, `data-card`, and
`KR-2026-12-08-the-trash-talk-tell-carousel.md`, `listicle-scripts`).

No `kirp_guest` field -- sourced from this repo's own script and Zillow's own published release,
not a Keeping It Real guest tactic. Reskins to KR cleanly.

---

## SLIDE 1 -- HOOK
**Headline:**
Your seller's net sheet is lying to them.

**Subhead:**
One number, when there should be two.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
Most sellers plan their whole move around one number.

**Subhead:**
Most estimates never show them the one that actually counts.

---

## SLIDE 3 -- THE TURN

**Headline:**
About two in three sellers help pay the buyer's costs.

**Body:**
Zillow's December 2025 Consumer Housing Trends Report found that about two-thirds of sellers covered some or all of the buyer's closing costs. If the take-home estimate only shows the full price, that seller is planning around a check the deal was never going to pay out. The smaller number at the closing table isn't a surprise. It's the number nobody showed them first.

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
Show two numbers at the listing meeting

**Numbered list:**
1. **Walk them through the clean number first.** "Here's what you walk away with if the buyer asks for nothing."
2. **Then walk them through the real one.** "Here's what you walk away with if you cover part of their closing costs."
3. **Put a line for it on every net sheet.** Not a footnote. A real line item, every single time.
4. **Tell them to plan on the smaller number.** That's the one the deal actually tends to pay.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
Show the smaller check first.

**Subhead:**
The seller who planned for it isn't the one calling you upset at the closing table.

---

## Data Source

- **Claim:** "About two-thirds of sellers covered some or all of the buyer's closing costs."
  - Source: Zillow, "Zillow report: Online research now shapes how most agent relationships begin," press release on the 2025 Consumer Housing Trends Report for Agents, published 2025-12-30: https://zillow.mediaroom.com/2025-12-30-Zillow-report-Online-research-now-shapes-how-most-agent-relationships-begin
  - Who was measured: home sellers (consumer-reported); sample size and fielding dates are not given in the release.
  - Status: confirmed, re-verified by direct fetch today, 2026-12-09. "About two-thirds" rendered as "about two in three" on slide 3 (ratio form, meaning unchanged).
- **Claim:** "Show the smaller check first" / the two-number listing-meeting script (slides 4-5)
  - Source: editorial recommendation, carried over from `scripts/stupid-things/STUPID-033-leaving-buyer-closing-costs-off-the-net-sheet.md`. Not a statistic.
- No other percentage, dollar figure, or numeric claim appears anywhere in this deck. The source script's second stat (Realtor.com, 39% of sellers expecting concessions) is deliberately left out to keep one number per Rule 1.3.

## Social Captions

_Not carried over from the KIRP deck. A podcast caption names the show; a Kale
caption speaks to an agent weighing a move. Written fresh per the current
caption rule: one sentence, no engagement asks, zero hashtags on LinkedIn,
Instagram, and Facebook (caption-and-hashtag-strategy.md Rule 0, 2026-10-19),
not the 3-5 hashtags an older placeholder used to call for._

### LinkedIn
If your listing presentation only has one take-home number on it, ask whether your brokerage ever taught you why that number is usually wrong.

### Instagram
A brokerage that trains you to show two numbers at every listing meeting is training you to keep sellers out of surprises at closing.

### Facebook
Chicago agents, if your net sheet template has one number instead of two, find out whether your brokerage actually trains you on this.
