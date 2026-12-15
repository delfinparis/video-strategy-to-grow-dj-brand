---
lane: "evergreen"
carousel_for: "The mistake of judging your business by today's activity instead of the activity from roughly 90 days back, sourced from today's news brief (data/news-briefs/2026-12-14.md), Top Stories, the Inman piece on harsh truths agents avoid"
hook_family: "myth-bust"
slide_count: "5"
goal: "engagement"
theme: "light"
byline: "none"
series_mark: "KALE REALTY"
generated: "2026-12-15"
reskinned_from: "KIRP-2026-12-15-the-90-day-echo-carousel"
---

# Carousel: the 90 day echo

Today's two rotation slots, per `data/carousel-topic-rotation.json`: `dont-make-this-mistake`
(`last_used: 2026-12-12`) is the unambiguous oldest, built here. `market-tip` and `stat` tie at
`last_used: 2026-12-13`; the companion deck resolves that tie to `stat`.

Sourced per Step 2(b), today's news brief (`data/news-briefs/2026-12-14.md`). Checked the
brief's three Realtor Tips options first (ST-0001 overpricing, ST-0014 disappearing after
close, ST-0017 vanishing before closing). All three are exhausted: ST-0001 and ST-0014 built
2026-10-07/10-08, ST-0017 built at least four times, most recently 2026-12-01
(`KIRP-2026-12-01-the-silence-before-closing-carousel.md`), and a wider bank pull
(`python3 scripts/stupid_things.py pick --count 30 --stdout`) confirmed every Stupid Things
entry with a real receipt (ST-0001, ST-0014, ST-0017, ST-0051, ST-0052, ST-0056, ST-0057,
ST-0010) has already shipped as a carousel -- the same wall `KIRP-2026-12-12-the-rate-you-
quoted-last-month-carousel.md` hit two days ago, solved the same way: pull from the news
brief's Top Stories instead of the exhausted bank.

Picked the Inman piece "5 harsh truths real estate agents aren't talking about but should be"
(Jimmy Burgess, Inman, published 2026-12-13, linked in today's brief). Fetched and read the
article directly rather than building from the headline alone. Its fifth truth -- "your
business today reflects the actions you took 90 days ago" -- is a specific, common, costly
mistake framing (agents read a slow pipeline off today's calendar and panic-chase a new tactic,
instead of recognizing it as the lagging result of low activity months back) that fits this
rotation slot cleanly and has zero hits for "90 day," "lagging," or "leading indicator" across
the carousels directory. Checked the other four truths too (nobody's coming to save you;
friends and family don't owe you business; being the best doesn't guarantee the deal; past
tactics expire) -- all general mindset points with no fresh specific-mistake angle, so this is
the one worth a build. Idea and framing are adapted from Burgess's column (attributed below);
the copy, examples, and payload on every slide are original, not lifted from his piece.

**No numeric or statistical claim appears on any slide.** The swap is a measurement-habit fix
(count conversations, not activity, and review the count on a lag), which Rule 1 permits
without a sourced figure attached.

**The one idea:** a dead pipeline this week isn't a this-week problem. It's the bill coming due
for the prospecting an agent skipped roughly three months back, and the fix is tracking the
number that predicts business on a 90-day delay instead of reacting to the calendar in front of
you.

Hook family `myth-bust` (corrects the belief that today's results are caused by today's effort),
differing from today's companion deck (`data-card`) and from the most recent carousel file
committed before today (`KIRP-2026-12-14-the-30-day-grip-carousel.md`, `insider-drop`).

No `kirp_guest` field -- sourced from a news article, not a Keeping It Real guest. Reskins to
KR cleanly.

---

## SLIDE 1 -- HOOK
**Headline:**
Your slow month started 90 days ago.

**Subhead:**
The number that actually predicts your business, and why most agents never track it.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
Your empty calendar today is not a today problem.

**Subhead:**
It's the bill for the prospecting you skipped roughly three months back.

---

## SLIDE 3 -- THE TURN

**Headline:**
Most agents read their business off the wrong clock.

**Body:**
A closing this month usually traces back to a conversation from months ago: the call, the open
house chat, the referral ask. A dry spell traces back the same way. When the pipeline looks
empty, the instinct is to panic and chase something new today. But today's results are the echo
of what got done, or skipped, back then. **Fix the thing that happened 90 days ago. The thing
happening today is already decided.**

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
Track the number that predicts your business

**Numbered list:**
1. **Count real conversations, not activity.** A conversation is a two-way exchange with someone who could buy, sell, or refer. A like on a post doesn't count.
2. **Set a weekly floor and log it every single week, win or lose.** A slow week shows up in this number about 90 days before it shows up in your bank account.
3. **Review the number on a quarter, not on a deal.** One closing can hide a dozen quiet weeks behind it, and one dry month just means the count was low back in the fall.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
The deal closing today was decided three months ago. So is the one that doesn't close three months from now.

**Subhead:**
Track the count, not the calendar, and the slow month stops being a surprise.

---

## Data Source

No numeric or statistical claim appears anywhere in this deck. The central idea (today's
business reflects activity from roughly 90 days earlier) is adapted from the fifth point in
Jimmy Burgess's Inman column "5 harsh truths real estate agents aren't talking about but should
be" (Inman, published 2026-12-13, inman.com/2026/12/13/5-harsh-truths-real-estate-agents-arent-
talking-about-but-should-be), surfaced in today's news brief's Top Stories section. The framing
is attributed; the specific copy, examples, and payload on every slide here are original, not
copied from the column. No source is needed for a number, because none is asserted.

## Social Captions

### LinkedIn
No one teaches new agents to track the one number that predicts a slow month 90 days before it hits, and that gap is where most pipelines actually break.

### Instagram
If your brokerage never showed you which number to track, a slow month looks like bad luck instead of the predictable result it actually is.

### Facebook
Chicago agents, the brokerage that trains you to count real conversations every week is the one that catches a slow quarter before it happens.
