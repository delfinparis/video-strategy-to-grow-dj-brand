---
lane: "evergreen"
carousel_for: "NAR's 2026 Profile of Home Buyers and Sellers (Nov 5, 2026): repeat buyers were 78% of purchases and 88% of buyers say they'd use their agent again, but most agents go dark the day the deal closes and never build a reason to be remembered"
hook_family: "the-mirror"
slide_count: "5"
goal: "engagement"
theme: "dark"
byline: "none"
series_mark: "KALE REALTY"
generated: "2026-12-30"
reskinned_from: "KIRP-2026-12-30-the-thirty-days-after-closing-carousel"
---

# Carousel: the thirty days after closing

Today's rotation, per `data/carousel-topic-rotation.json`: `dont-make-this-mistake` is the
unambiguous oldest (`last_used: 2026-12-27`). Second slot per the tie-break convention noted in
`KIRP-2026-12-29-the-deductible-nobody-reads-carousel.md` (earlier position in the `topics` array
wins a tie): `market-tip` and `do-this-dont-do-that` both show `last_used: 2026-12-28`, and
`market-tip` is listed first, so it wins and is built as the companion deck,
`KIRP-2026-12-30-the-reserve-study-check-carousel.md`.

Sourced per Step 2(d): no `data/news-briefs/2026-12-30.md` or `2026-12-29.md` exists, and
`data/news-briefs/stat-bank.json` is gitignored and not present in this clone (it lives on D.J.'s
Mac only, per `docs/series/carousel-standard.md`'s stat-sourcing table). The 2026-12-28 brief's
"Realtor tips" section carries `ST-0014`, "disappearing after closing," with a receipt pointer to
"NAR 2025 Profile of Home Buyers and Sellers, 88% would use their agent again." Re-verifying that
receipt at build time, per Rule 1, surfaced a mismatch the brief's own citation got wrong:

The 88% figure is NOT in the 2025 Profile (which reports 91%, "91% of buyers would use their agent
again or recommend them to others"). It is in the **2026** Profile of Home Buyers and Sellers,
NAR press release "First-Time Home Buyer Share Inches Up to 22%, Median Age Remains at Record High
of 40," published 2026-11-05: "88% of buyers would use their agent again or recommend them to
others." The same release states repeat buyers made up 78% of home purchases. Both confirmed by
direct fetch of the NAR newsroom page, 2026-12-30. Corrected citation used below; `ST-0014`'s bank
entry should be fixed to point at the 2026 edition, not the 2025 one.

**The one idea:** most buyers already say they'd come back. The thing that kills the rehire isn't
the buyer forgetting the agent exists, it's the agent going quiet the day the commission clears and
never giving that buyer a reason to remember them specifically when they move again.

Hook family `the-mirror`, differing from the companion deck (`system-indictment`) and from the most
recently committed file before today (`KIRP-2026-12-29-dont-tell-me-im-right-carousel.md`,
`myth-bust`).

No `kirp_guest` field. Sourced from a NAR press release, not a Keeping It Real guest tactic.
Reskins to KR cleanly.

---

## SLIDE 1 -- HOOK
**Headline:**
You stopped texting the day you got paid.

**Subhead:**
Here's the number that says that was the wrong move.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
Most of your past buyers will buy again. Most won't call you first.

**Subhead:**
The gap isn't loyalty. It's follow-up.

---

## SLIDE 3 -- THE TURN

**Headline:**
They don't forget you. They just can't **find** you.

**Body:**
NAR's 2026 Profile of Home Buyers and Sellers found repeat buyers made up 78% of all home
purchases this year, and 88% of buyers said they'd use their agent again or recommend them to
others. The goodwill is already sitting there. What kills it is the 30 days after closing, when
most agents answer nothing, chase the next deal, and never give that buyer a reason to remember
them specifically instead of whoever's name comes up next.

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
What to do in the 30 days after closing

**Numbered list:**
1. **Say it at the closing table.** "My job doesn't end today. Anything comes up with the house, you call me first."
2. **Check in at 48 hours.** Utility transfers, garage remotes, the repair credit, whatever is still open.
3. **Put a 30-day follow-up on your calendar before you leave the table.** Not a pitch, just a check-in.
4. **Send one note at the one-year mark.** That's the message still sitting there when they're ready to move again.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
The sale ends. The **relationship** is the job that pays you next.

**Subhead:**
Put the 30-day follow-up on the calendar before you leave the closing table.

---

## Data Source

- **Claim:** "88% of buyers would use their agent again or recommend them to others."
  - Source: National Association of REALTORS, press release "First-Time Home Buyer Share Inches
    Up to 22%, Median Age Remains at Record High of 40" (the 2026 Profile of Home Buyers and
    Sellers release), published 2026-11-05.
    https://www.nar.realtor/newsroom/first-time-home-buyer-share-inches-up-to-22-median-age-remains-at-record-high-of-40
  - Exact wording confirmed by direct fetch: "88% of buyers would use their agent again or
    recommend them to others."
  - Status: confirmed, fetched directly 2026-12-30.
- **Claim:** "repeat buyers made up 78% of all home purchases this year"
  - Source: same NAR release as above, confirmed by direct fetch, 2026-12-30.
  - Status: confirmed.
- **Fabrication audit / correction note:** the 2026-12-28 news brief's `ST-0014` entry
  attributed the 88% figure to the "NAR 2025 Profile of Home Buyers and Sellers." That report
  exists and reports a different number: 91% of buyers would use their agent again or recommend
  them, per NAR's 2025-edition coverage. The 88% figure belongs to the 2026 edition, released
  2026-11-05, not the 2025 one. This deck uses only the verified 2026-edition figure and does not
  speak the 91% number, since mixing the two editions in one sentence would combine two different
  surveys as if they were one stat. No causal claim is made about why buyers don't rehire; the
  deck's "can't find you" framing is editorial commentary on the follow-up gap, not a sourced
  statistic.

## Social Captions

_Not carried over from the KIRP deck. A podcast caption names the show; a Kale caption speaks to
an agent weighing a move. Zero hashtags on LinkedIn, Instagram, and Facebook per the current
caption rule (`docs/caption-and-hashtag-strategy.md` Rule 0, 2026-10-19), one sentence each, no
em dashes, no engagement ask._

### LinkedIn
If your last three closings never got a 30-day check-in, you're handing your own repeat business to whoever calls that client next.

### Instagram
Chicago agents, 88% of buyers say they'd use their agent again, so the real question is whether your brokerage gives you a system for the 30 days after closing or leaves you to remember on your own.

### Facebook
Most past clients would hire their agent again, the ones who actually get rehired are the ones whose brokerage builds in the follow-up instead of leaving it to memory.
