---
lane: "evergreen"
carousel_for: "The dont-make-this-mistake rotation slot (unambiguous oldest, last_used 2026-12-01): ST-0052 from data/stupid-things.md, undisclosed referral kickbacks from inspectors, lenders, or title companies, anchored to RESPA Section 8 (12 U.S.C. 2607 and 12 CFR 1024.14)"
hook_family: "data-card"
slide_count: "5"
goal: "engagement"
theme: "light"
byline: "none"
series_mark: "KALE REALTY"
generated: "2026-12-04"
reskinned_from: "KIRP-2026-12-04-the-paid-referral-carousel"
---

# Carousel: the paid referral

Companion deck to `KIRP-2026-12-04-the-spigot-text-carousel.md`. `dont-make-this-mistake`
(`last_used: 2026-12-01`) is the unambiguous oldest topic in `data/carousel-topic-rotation.json`.

Sourced per Step 2(d)/(c) in sequence: no `data/news-briefs/2026-12-04.md` or `2026-12-03.md`
exists in this checkout, and `data/news-briefs/stat-bank.json` is not present either. The only
walk-and-talk scripts committed in the last few days (`NF-114`, `NF-115`, the EU|ME event promo,
`BP-036`/`037`/`038`) are news or Broker Problems recruiting-wedge content, none of which is a
mistake-and-fix. Built instead from this repo's own `data/stupid-things.md` bank.

**The angle was checked against every carousel already shipped first.** `ST-0017` (vanishing
during the week before closing) was the obvious fit, but it has already been built three times
(`KIRP-2026-09-18-closing-week-silence-carousel.md`, `KIRP-2026-10-11-the-week-before-closing-silence-carousel.md`,
`KIRP-2026-12-01-the-silence-before-closing-carousel.md`), so it was skipped. Every bank entry
with a confirmed receipt and an open angle was cross-checked against every `ST-` id already
referenced anywhere in `scripts/carousels/` (35 distinct ids). `ST-0052` (undisclosed referral
kickbacks, receipt RESPA Section 8) is the only confirmed-receipt entry with an open angle that
has never been built into a carousel.

**The one idea:** "use my guy" for the lender, inspector, or title company is a federal
disclosure law, not a courtesy, the moment money moves for the referral.

Hook family `data-card` (the headline carries the legal stakes, not a number, but the slide reads
as a fact card), differing from the companion deck (`one-tactic-breakdown`) and from the two most
recently committed carousel files before today (`KIRP-2026-12-03-the-do-not-list-carousel.md`,
`listicle-scripts`, and `KIRP-2026-12-03-the-team-split-tax-carousel.md`, `myth-bust`).

No `kirp_guest` field -- this is sourced from this repo's own bank entry, not a Keeping It Real
guest tactic. Reskins to KR cleanly.

**Re-verified today, 2026-12-04**, per Rule 1's reuse rule (the bank's own verification is dated
2026-09-10). Web search today confirmed 12 CFR 1024.14's referral-fee prohibition and 12 U.S.C.
2607(d)'s criminal fine ($10,000) and imprisonment (one year) penalty, plus the private right of
action for three times the settlement-service charge, against HUD, FindLaw, and Cornell LII
summaries of the current statute text. No amendment to these figures was found.

---

## SLIDE 1 -- HOOK
**Headline:**
Your "preferred vendor" list might break federal law.

**Subhead:**
If you get paid for the referral, the law says you have to say so.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
Most agents say "use my guy" without a second thought.

**Subhead:**
If money moves when the client says yes, federal law says they have to be told first.

---

## SLIDE 3 -- THE TURN

**Headline:**
Here's the law.

**Body:**
RESPA Section 8 bans accepting any fee, kickback, or thing of value for referring a client to a
lender, inspector, or title company, confirmed at **12 CFR 1024.14**. The penalty under **12
U.S.C. 2607(d)**: a fine up to **ten thousand dollars** and up to a year in jail, and anyone
harmed can sue for **three times** what they paid. The referral itself is not the problem. The
undisclosed money behind it is.

---

## SLIDE 4 -- PAYLOAD

**Headline:**
Before your next referral:

**Numbered list:**
1. **Put any affiliated-business arrangement in writing.** Before the client picks anyone, not
   after.
2. **Say it plainly.** "I get nothing if you use them. I recommend them because they're good."
3. **Hand over three independent options.** Let the client choose, not just the one person you
   benefit from.
4. **Disclose every dollar.** A marketing fee, a referral payment, a stake in the company. All
   of it.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
Here's what you do now.

**Subhead:**
Before your next referral, say out loud whether you get paid for it.

---

## Data Source

- "No person shall give and no person shall accept any fee, kickback, or thing of value pursuant
  to any agreement or understanding, oral or otherwise, that business incident to or a part of a
  real estate settlement service involving a federally related mortgage loan shall be referred to
  any person."
  - Source: 12 CFR 1024.14 (Regulation X, implementing RESPA Section 8, 12 U.S.C. 2607).
  - Status: confirmed. Not a statistic. Re-verified 2026-12-04 against Cornell LII's current text
    of 12 CFR 1024.14 and the CFPB's own eRegulations page for the section.
- "Any person or persons who violate the prohibitions or limitations of this section shall be
  fined not more than $10,000 or imprisoned for not more than one year, or both."
  - Source: 12 U.S.C. 2607(d)(1).
  - Status: confirmed. Not a statistic (a statutory penalty amount, carried over from
    `data/stupid-things.md` entry `ST-0052`, originally verified 2026-09-10). Re-verified
    2026-12-04 against HUD's own summary memo and FindLaw's current RESPA Section 8 explainer;
    no amendment found.
- "Any person or persons who violate the provisions of this section shall be liable to the person
  or persons charged for the settlement service involved in the violation in an amount equal to
  three times the amount of any charge paid for such settlement service."
  - Source: 12 U.S.C. 2607(d)(2).
  - Status: confirmed, same re-verification as above.
- **Not claimed:** the slides do not say referral fees are common or that any specific agent,
  brokerage, or vendor has violated this law. The statute and its penalties are stated as written;
  no enforcement statistic is cited or implied.

## Social Captions

_Not carried over from the KIRP deck. A podcast caption names the show; a Kale
caption speaks to an agent weighing a move. Written fresh per the current
caption rule: one sentence, no engagement asks, zero hashtags on LinkedIn,
Instagram, and Facebook (caption-and-hashtag-strategy.md Rule 0, 2026-10-19),
not the 3-5 hashtags the placeholder above used to call for._

### LinkedIn
Getting paid for a vendor referral and never disclosing it is a federal violation, and most brokerages never teach agents that rule.

### Instagram
If your brokerage never taught you the federal rule on disclosing a paid vendor referral, ask yourself what else they skipped.

### Facebook
Chicago agents, know the federal disclosure rule on vendor referrals before your next one, most brokerages never teach it.
