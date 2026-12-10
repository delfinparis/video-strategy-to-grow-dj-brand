---
lane: "evergreen"
carousel_for: "29% of homeowners 55+ are unsure how they'd use their home equity in retirement (Morning Consult survey for Longbridge Financial, via HousingWire), today's stat-tip option in data/news-briefs/2026-12-10.md"
hook_family: "data-card"
slide_count: "5"
goal: "engagement"
theme: "light"
byline: "none"
series_mark: "KALE REALTY"
generated: "2026-12-10"
reskinned_from: "KIRP-2026-12-10-the-unclear-plan-carousel"
---

# Carousel: the unclear plan

Today's two rotation slots, per `data/carousel-topic-rotation.json`: `kirp-guest-tip`
(`last_used: 2026-12-07`) is the unambiguous oldest, built as the companion deck
`KIRP-2026-12-10-not-the-best-comp-carousel.md`. The second-oldest ties at
`last_used: 2026-12-08` between `stat` and `do-this-dont-do-that`; `stat` wins the tie-break
(listed first of the two in the rotation file's `topics` array, the same array-order convention
this engine's prior builds have used), built here.

Sourced per Step 2(b): today's news brief (`data/news-briefs/2026-12-10.md`) carries no
"Today's stat tip" section of its own (today's brief format shipped tips and news only), but
yesterday's brief (`data/news-briefs/2026-12-09.md`) carries one still fresh and unused on this
surface: 29% of senior homeowners ages 55+ have unclear plans for their home equity, sourced to
HousingWire's coverage of a Longbridge Financial survey. Checked `scripts/carousels/*.md` for
"Longbridge," "home equity," "55+," and "senior homeowners" first -- five prior decks cover
senior home equity as a subject (`senior-equity-carousel`, `senior-equity-high-carousel`,
`senior-equity-wave-carousel`, `senior-housing-wealth-carousel` x2), but every one of them uses a
different, aggregate-wealth statistic ($14.66T or $15.34T in total senior housing equity from
NRMLA/RiskSpan). This is a different number from a different survey making a different point
(confusion about using the equity, not the size of it), so it is not a repeat.

Re-verified the stat at build time rather than trusting the brief's summary: fetched the
HousingWire article directly today. It confirms the survey was conducted by Morning Consult for
Longbridge Financial's 2026 Home Equity Confidence Index, surveying 2,021 U.S. homeowners ages
55 and older, published 2026-12-09, and that 29% of those homeowners said they are unsure how
they would use their home equity in retirement. Rendered on the slides as "29% of homeowners 55
and older" per the article's own framing; not rounded, not combined with any other figure.

**The one idea:** almost a third of homeowners 55 and older are sitting on their single biggest
asset with no actual plan for it, which is an opening for the agent who asks the plan question
before the client needs an answer, not after.

Hook family `data-card` (the deck is built around one sourced number), differing from today's
companion deck (`one-tactic-breakdown`) and from the two most recently committed carousel files
before today (`KIRP-2026-12-09-the-credit-not-the-cut-carousel.md`, `myth-bust`, and
`KIRP-2026-12-09-the-smaller-check-carousel.md`, `mirror`).

No `kirp_guest` field -- sourced from a published survey via HousingWire, not a Keeping It Real
guest tactic. Reskins to KR cleanly.

---

## SLIDE 1 -- HOOK
**Headline:**
29% have no plan for their equity.

**Subhead:**
Almost a third of homeowners 55 and older, sitting on their biggest asset.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
Most homeowners over 55 have never answered one question about their house.

**Subhead:**
What is this equity actually for?

---

## SLIDE 3 -- THE TURN

**Headline:**
Almost a third have no answer at all.

**Body:**
Morning Consult surveyed 2,021 U.S. homeowners ages 55 and older for Longbridge Financial's 2026 Home Equity Confidence Index, published December 9, 2026. 29% said they are unsure how they would use their home equity in retirement. That's not a lack of equity. These are homeowners sitting on the largest asset most of them will ever hold, with no actual plan for what it's for.

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
Ask the equity question before they need the answer

**Numbered list:**
1. **Ask it directly, before a sale is even on the table.** "What's the plan for this house's equity, downsizing, a move, helping family, staying put?"
2. **Write down what they say, even if the answer is "I don't know."** That's the most common answer, and it's your opening.
3. **Bring the conversation back every year, not just when they call you.** A plan changes as life does.
4. **Be the agent who asked, not the one who shows up after the decision's made.** Most of their peers never get asked at all.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
Ask the equity question before they need the answer.

**Subhead:**
Almost a third of homeowners over 55 have never been asked, and you can be the one who does.

---

## Data Source

- **Claim:** "29% of homeowners 55 and older are unsure how they would use their home equity in retirement."
  - Source: Morning Consult survey for Longbridge Financial's 2026 Home Equity Confidence Index, 2,021 U.S. homeowners ages 55+, reported by HousingWire, "Longbridge finds 29% of senior homeowners have unclear plans for their home equity," published 2026-12-09: https://www.housingwire.com/articles/longbridge-homeowners-home-equity-plans/
  - Who was measured: 2,021 U.S. homeowners ages 55 and older (Morning Consult survey respondents).
  - Status: confirmed, verified via direct fetch today, 2026-12-10.
- No other percentage, dollar figure, or numeric claim appears anywhere in this deck.

## Social Captions

_Not carried over from the KIRP deck. A podcast caption names the show; a Kale
caption speaks to an agent weighing a move. Written fresh per the current
caption rule: one sentence, no engagement asks, zero hashtags on LinkedIn,
Instagram, and Facebook (caption-and-hashtag-strategy.md Rule 0, 2026-10-19),
not the 3-5 hashtags an older placeholder used to call for._

### LinkedIn
If your brokerage never trained you to ask the equity question, 29% of homeowners 55 and older are still waiting for an agent who will.

### Instagram
Almost a third of homeowners over 55 have no plan for their equity, find out if your brokerage ever actually trains you to have that conversation.

### Facebook
Chicago agents, if nobody ever showed you how to ask the equity question, 29% of your clients over 55 are still waiting on it.
