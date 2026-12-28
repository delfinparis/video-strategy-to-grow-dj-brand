---
lane: "evergreen"
carousel_for: "NAR's 2026 Profile of Home Buyers and Sellers, reported by The Close 2026-11-19: 88% of buyers say they'd use their agent again or recommend them, but only 24% of repeat buyers actually hired an agent they'd worked with before"
hook_family: "swap-list"
slide_count: "5"
goal: "engagement"
theme: "dark"
byline: "none"
series_mark: "KALE REALTY"
generated: "2026-12-28"
reskinned_from: "KIRP-2026-12-28-the-rehire-you-never-get-carousel"
---

# Carousel: the rehire you never get

Today's two rotation slots, per `data/carousel-topic-rotation.json`: `do-this-dont-do-that` is
the unambiguous oldest (`last_used: 2026-12-25`), built here. The second-oldest ties at
`last_used: 2026-12-26` between `market-tip` and `kirp-guest-tip`; `market-tip` wins the
tie-break (listed first of the two in the rotation file's `topics` array, the same convention
the 2026-12-27 routine used), built as the companion deck,
`KIRP-2026-12-28-the-appeal-that-failed-carousel.md`.

Sourced per Step 2(b): no `data/news-briefs/2026-12-28.md` exists yet, so read yesterday's
(`2026-12-27.md`). Its "Realtor tips" section carries ST-0014 (agents who disappear after
closing), whose receipt there cites "88% of buyers say they would use their agent again" from
"NAR 2025 Profile of Home Buyers and Sellers." Re-verifying that figure at build time, per Rule
1, turned up a real problem: 88% in the 2025 Profile is the share of buyers who *used* an agent
at all, not the "would use again" figure, which was 91% that year. The 88%/"would use again"
pairing actually belongs to the newer **2026** Profile of Home Buyers and Sellers (released
2026-11-05, covering transactions closed July 2025 to June 2026), where agent use itself rose
to 90% and the "would use again or recommend" figure landed at 88%. Rather than ship the
brief's mislabeled citation, this deck pulls the correct, current-year figure directly, plus a
second one from the same report that the brief never had: only 24% of *repeat* buyers actually
hired an agent they'd worked with before. ("More Homebuyers and Sellers Are Hiring Agents, but
NAR Finds a Repeat-Business Gap," The Close, byline The Close Staff, published 2026-11-19,
reporting on NAR's 2026 Profile of Home Buyers and Sellers.)

**The one idea:** the goodwill is already there. 88% of buyers have already decided they'd come
back to you. What's missing is everything between the closing table and the next time they buy,
which is a system problem, not a relationship problem. The source article itself cautions that
the 88% and 24% figures "measure different groups and behaviors, rather than a direct retention
rate," so this deck keeps them as two separate facts from the same report, never fused into a
single implied "you lost 64 points of business" claim.

Hook family `swap-list` (the stop-doing / do-this-instead shape, matching the `do-this-dont-
do-that` topic type), differing from the companion deck (`one-tactic-breakdown`) and from the
two most recently committed files before today (`KIRP-2026-12-27-the-affordability-number-
carousel.md`, `named-stakes`, and `KIRP-2026-12-27-the-reduction-schedule-carousel.md`,
`mirror`).

No `kirp_guest` field -- sourced from a NAR survey reported by a trade outlet, not a Keeping It
Real guest tactic. Reskins to KR cleanly.

---

## SLIDE 1 -- HOOK
**Headline:**
Stop assuming they'll **call you back.**

**Subhead:**
Most of them want to. Most of them never do.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
Most buyers say they'd use their agent again.

**Subhead:**
Most of them never actually get the chance to prove it.

---

## SLIDE 3 -- THE TURN

**Headline:**
88 percent would. Only 24 percent do.

**Body:**
NAR's 2026 Profile of Home Buyers and Sellers asked buyers if they'd use their agent again. 88
percent said probably or definitely yes. The same report found that among buyers who'd bought
before, only 24 percent actually hired an agent they'd worked with in the past (The Close,
2026). Different questions, not a strict before-and-after number, but the direction isn't
subtle. Goodwill at the closing table doesn't survive on its own for two, three, five years.

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
What to do instead of hoping they remember you

**Numbered list:**
1. **Stop letting the closing table be the last touch.** Put a 30-day, 6-month, and 1-year
   check-in on the calendar before you leave it.
2. **Stop waiting for them to think of you first.** Send a market or home-value update twice a
   year, even when you have nothing to sell them.
3. **Stop trusting your memory to run this.** Log every past client's closing date in your CRM
   so the system reminds you, not your memory.
4. **Stop saying "client for life" with no plan behind it.** Name the actual next touch point
   out loud before they leave the closing table.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
They already decided they'd use you again.

**Subhead:**
Stay in front of them long enough to get the call.

---

## Data Source

- **Claim:** "88 percent of buyers in NAR's 2026 Profile of Home Buyers and Sellers said they
  would probably or definitely use their agent again or recommend them, but only 24 percent of
  repeat buyers actually hired an agent they'd worked with before."
  - Source: "More Homebuyers and Sellers Are Hiring Agents, but NAR Finds a Repeat-Business
    Gap," The Close, byline The Close Staff, published 2026-11-19, reporting on NAR's 2026
    Profile of Home Buyers and Sellers (released 2026-11-05; annual survey of recent buyers and
    sellers whose transactions closed July 2025 through June 2026).
    https://theclose.com/news/news-nar-2026-real-estate-agent-use/
  - Who was measured: recent home buyers and sellers, consumer-reported. Not an agent survey.
  - Status: confirmed, fetched directly 2026-12-28.
- **Correction note:** yesterday's news brief (`data/news-briefs/2026-12-27.md`) attributed an
  88% "would use again" figure to the **2025** Profile. Re-verification found the 2025 Profile's
  "would use again" figure was actually 91%; 88% that year was the share of buyers who used an
  agent at all. The 88%/"would use again" and 24%/"actually rehired" pairing both belong to the
  **2026** Profile instead, and that is the pair used on these slides. No figure from the 2025
  Profile appears anywhere in this deck.
- **Fabrication audit:** both figures trace verbatim to The Close's reporting on the 2026
  Profile. The source article itself notes the two numbers "measure different groups and
  behaviors, rather than a direct retention rate," which is why slide 3 keeps them as two
  separate sentences rather than computing or implying a single "64-point loss" figure.

## Social Captions

_Written fresh for Kale, not carried over from the KIRP deck. Zero hashtags on LinkedIn,
Instagram, and Facebook per the current caption rule (`docs/caption-and-hashtag-strategy.md`
Rule 0, 2026-10-19), which overrides the older 3-5 hashtag guidance. One sentence each, no em
dashes, no engagement ask, aimed at an agent weighing whether their current brokerage is
actually building them a repeat-business system._

### LinkedIn
Most agents already have the goodwill to get rehired, what they are missing is a brokerage that builds the follow-up system for them.

### Instagram
Chicago agents, if your brokerage never built you a past-client follow-up system, that 24 percent rehire rate is coming for you too.

### Facebook
Your past buyers already decided they would use you again, worth asking whether your brokerage ever gave you a system to stay in front of them.
