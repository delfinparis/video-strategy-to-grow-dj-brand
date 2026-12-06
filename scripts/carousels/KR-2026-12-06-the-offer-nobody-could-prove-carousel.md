---
lane: "evergreen"
carousel_for: "The do-this-dont-do-that rotation slot (unambiguous oldest, last_used 2026-12-03): ST-0061 from data/stupid-things.md, writing a full-price offer for a buyer with no pre-approval letter or proof of funds, set against NAR's own October 2026 contract-termination data"
hook_family: "data-card"
slide_count: "5"
goal: "engagement"
theme: "dark"
byline: "none"
series_mark: "KALE REALTY"
generated: "2026-12-06"
reskinned_from: "KIRP-2026-12-06-the-offer-nobody-could-prove-carousel"
---

# Carousel: the offer nobody could prove

Today's two rotation slots, per `data/carousel-topic-rotation.json`: `do-this-dont-do-that`
(`last_used: 2026-12-03`) is the unambiguous oldest and is built here. The second-oldest ties
at `last_used: 2026-12-04` between `dont-make-this-mistake` and `kirp-guest-tip`;
`dont-make-this-mistake` wins the tie-break (listed first of the two in the rotation file's
`topics` array, the same convention used on 2026-12-05 and 2026-09-17), built in the companion
deck `KIRP-2026-12-06-the-hallway-leak-carousel.md`. `kirp-guest-tip` stays queued and is now
the actual oldest entry for tomorrow.

Sourced per Step 2(b)/(c)/(d) in sequence, same checkout gaps as the last several days: no
`data/news-briefs/2026-12-06.md` or `2026-12-05.md` exists (newest on disk is still
`2026-11-25.md`), `data/news-briefs/stat-bank.json` does not exist in this checkout, and no
walk-and-talk script has been committed since NF-114/NF-115 on 2026-12-02, which were already
spent as a carousel source on 2026-12-03.

Built instead from this repo's own `data/stupid-things.json` bank, entry **ST-0061** ("Writing a
full-price offer for a buyer with no pre-approval or proof of funds"). Checked against every
`ST-####` id referenced anywhere in `scripts/carousels/` before building -- ST-0061 has not been
used in a prior carousel. Its receipt was `status: needed`, so the contract-risk framing is
grounded instead in a fresh, live, web-verified NAR figure fetched directly from the source
today: the REALTORS® Confidence Index Survey for October 2026 (published 2026-11-12), which puts
contract terminations at 7 percent in the trailing three months. That figure is reported as
general market context, not as evidence that NAR attributes those terminations to missing
pre-approval letters specifically -- no such breakdown exists in the report, and this deck does
not claim one.

**The one idea:** a full-price offer with nothing behind it is not actually the strongest offer
in the stack; a lower, verified one often is, because sellers who have been burned by a
termination read proof, not just price.

Hook family `data-card` (slide 1 is built around the trailing-three-months termination
percentage), differing from the companion deck (`pov-relatable`) and from the most recent file
committed before today (`KIRP-2026-12-05-the-smaller-pie-carousel.md`, `myth-bust`).

No `kirp_guest` field -- this is sourced from the repo's own tip bank and a public NAR survey,
not a Keeping It Real guest tactic. Reskins to KR cleanly.

---

## SLIDE 1 -- HOOK
**Headline:**
7 percent of contracts never close.

**Subhead:**
A full price offer with nothing to back it up is an easy way to become one of them.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
Full price. Seller still said no.

**Subhead:**
The buyer could not prove they actually had the money.

---

## SLIDE 3 -- THE TURN

**Headline:**
What the letter actually proves.

**Body:**
A pre-qualification is a number the buyer gave you over the phone, unchecked. A pre-approval
means a lender already verified income, credit, and assets, and signed off on a dollar amount.
NAR's own survey found **7 percent** of contracts fail within three months of going under
contract. A seller who has lived through one of those failures reads an unverified full price
offer as a risk, not a win.

---

## SLIDE 4 -- PAYLOAD

**Headline:**
Do this before you write another offer:

**Numbered list:**
1. **Send every buyer to a lender before the first showing.** A verified buyer moves faster and
   writes a stronger offer the moment the right house shows up.
2. **Require a pre-approval letter, not a pre-qualification.** Ask the lender directly what
   underwriting has already checked.
3. **Get proof of funds in writing for any cash portion.** A bank or brokerage statement, never
   a verbal number.
4. **Attach the letter to the offer itself.** A full price offer with no proof attached reads
   like a guess.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
Here's what you do now.

**Subhead:**
Before your next offer goes out, call the lender yourself and confirm the letter is real and
current. A number with proof behind it beats a bigger number without it.

---

## Data Source

- "7% of contracts were terminated in the last three months, flat from 7% one month ago and 7%
  one year ago."
  - Source: National Association of Realtors, REALTORS® Confidence Index Survey, October 2026
    report, cms.nar.realtor, published 2026-11-12.
  - Status: confirmed, fetched and verified directly against the source PDF today (2026-12-06).
- Practice and swap: sourced from this repo's own `data/stupid-things.json` bank, entry
  **ST-0061** ("Writing a full-price offer for a buyer with no pre-approval or proof of funds"),
  banked 2026-08-13. Confirmed unused in any prior carousel by checking every `ST-####` id
  referenced in `scripts/carousels/`.
- **Not claimed:** the NAR figure is general market context about contract failure rates. The
  report does not break terminations down by cause, and this deck does not say or imply that
  7 percent of terminations were caused by missing pre-approval letters.
- The pre-qualification vs. pre-approval distinction (slide 3) is standard mortgage underwriting
  practice -- a pre-qualification is a self-reported, unverified estimate; a pre-approval follows
  lender verification of income, credit, and assets -- not a cited statistic requiring a Rule 1
  source.

## Social Captions

_Not carried over from the KIRP deck. A podcast caption names the show; a Kale
caption speaks to an agent weighing a move. Written fresh per the current
caption rule: one sentence, no engagement asks, zero hashtags on LinkedIn,
Instagram, and Facebook (caption-and-hashtag-strategy.md Rule 0, 2026-10-19),
not the 3-5 hashtags the placeholder above used to call for._

### LinkedIn
If your brokerage has never walked you through verifying a buyer's financing before you write an offer, that's a training gap worth asking about.

### Instagram
A full price offer can still lose if nobody taught you to verify the buyer first, ask what training your brokerage actually gives you.

### Facebook
Chicago agents, ask your brokerage what they teach you about verifying a buyer's financing before you ever write an offer.
