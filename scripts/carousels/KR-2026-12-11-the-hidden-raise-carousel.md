---
lane: "evergreen"
carousel_for: "Escrow payments rising on fixed-rate loans as insurance and taxes climb, from today's stat tip in data/news-briefs/2026-12-10.md, re-verified directly against the HousingWire article"
hook_family: "named-stakes"
slide_count: "5"
goal: "engagement"
theme: "light"
byline: "none"
series_mark: "KALE REALTY"
generated: "2026-12-11"
reskinned_from: "KIRP-2026-12-11-the-hidden-raise-carousel"
---

# Carousel: the hidden raise

Today's two rotation slots, per `data/carousel-topic-rotation.json`: `do-this-dont-do-that`
is the unambiguous oldest, built as the companion deck
`KIRP-2026-12-11-the-untracked-pipeline-carousel.md`. The second-oldest ties at
`last_used: 2026-12-09` between `market-tip` and `dont-make-this-mistake`; `market-tip` wins
the tie-break (listed first in the rotation file's `topics` array), built here.

Sourced per Step 2(b): no `data/news-briefs/2026-12-11.md` exists yet, so this uses yesterday's
brief, `data/news-briefs/2026-12-10.md`, "Today's stat tip" section -- the escrow shortage
stat, which is also the #3 NF candidate in the same brief. Re-verified at build time rather than
trusting the brief: fetched the HousingWire article directly today. It confirms "about 65% of
escrow accounts" are projected short in 2026 per Cotality's projection, with an average gap of
$2,157 (about $180/month spread over a year), published 2026-12-10, byline Erik Gamblin. Checked
`scripts/carousels/*.md` for "escrow," "2,157," and "Cotality" first -- the only Cotality hits
are an unrelated Case-Shiller home-price deck, so this stat has never run on this surface.

**The one idea:** a fixed interest rate does not fix the monthly payment, because property taxes
and insurance premiums ride inside escrow and both are climbing, and the agent who says so before
closing is the one the buyer trusts when the adjustment letter shows up next year. Hook family
`named-stakes` (names the dollar cost of staying quiet), last used
`KIRP-2026-11-05-lender-referral-lock-carousel.md`; differs from today's companion
(`swap-list`) and from the two most recently committed files before today
(`KIRP-2026-12-10-not-the-best-comp-carousel.md`, `one-tactic-breakdown`, and
`KIRP-2026-12-10-the-unclear-plan-carousel.md`, `data-card`).

No `kirp_guest` field -- sourced from HousingWire and Cotality, not a Keeping It Real guest
tactic. Reskins to KR cleanly.

---

## SLIDE 1 -- HOOK
**Headline:**
Your buyer's fixed rate still isn't fixed.

**Subhead:**
The payment can climb anyway. Here's why.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
A locked rate doesn't lock the payment.

**Subhead:**
Taxes and insurance ride along for the whole loan, and both are climbing.

---

## SLIDE 3 -- THE TURN

**Headline:**
About 65% of escrow accounts are projected short in 2026.

**Body:**
Cotality's 2026 projection, reported by HousingWire, puts the average shortage at $2,157, or roughly $180 extra a month once the lender spreads the makeup payment across the year. That gap moves with rising insurance premiums and reassessed property taxes, not with the interest rate on the note. A buyer who locked a 6% rate last spring can still open a letter this year raising their payment by well over a hundred dollars, and most never see it coming because nobody told them escrow could do that.

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
Say this before you ever get to closing

**Numbered list:**
1. **Tell every buyer up front.** "Your rate is locked. Your payment isn't, because taxes and insurance aren't."
2. **Stress-test the insurance line before they write an offer.** Call for a current quote, not last year's number, and show them the real monthly total.
3. **Flag the reassessment calendar.** Tell them when the township or county last reassessed the property, and roughly when it's due again.
4. **Put the warning in writing now.** An escrow adjustment letter a year from now should confirm what you already told them, not surprise them.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
Say it before closing, not after the letter arrives.

**Subhead:**
The agent who warned them is the one they call next time.

---

## Data Source

- **Claim:** "About 65% of escrow accounts are projected to be short in 2026, with an average gap of $2,157 that resets monthly payments" / roughly $180 extra a month.
  - Source: Cotality's 2026 projection, reported in HousingWire, "The hidden cost shock in your mortgage payment," byline Erik Gamblin (owner, Freedom Insurance Group), published 2026-12-10: https://www.housingwire.com/articles/homeowners-insurance-escrow-payments/
  - Status: confirmed, re-verified by direct fetch today, 2026-12-11. Cotality's underlying statement was made to CNBC per the article; HousingWire is the carrying publication cited on slide 3.
  - Cause named in the article: escrow adjusts when property taxes and homeowners insurance premiums change; insurance costs have risen roughly 45% since 2019 per Cotality, cited for context only, not spoken on a slide.
- No other percentage or dollar figure appears anywhere in this deck.

## Social Captions

_Not carried over from the KIRP deck. A podcast caption names the show; a Kale
caption speaks to an agent weighing a move. Written fresh per the current
caption rule: one sentence, no engagement asks, zero hashtags on LinkedIn,
Instagram, and Facebook (caption-and-hashtag-strategy.md Rule 0, 2026-10-19),
not the 3-5 hashtags an older placeholder used to call for._

### LinkedIn
If your brokerage never trains you on escrow shocks, about 65% of borrowers are projected to see one in 2026, and your buyers will ask you why.

### Instagram
Agents, warn your buyers now that a locked rate doesn't lock the payment, because escrow moves with insurance and taxes every year.

### Facebook
A good brokerage trains you to flag the escrow surprise before closing, not after your buyer's payment jumps next year.
