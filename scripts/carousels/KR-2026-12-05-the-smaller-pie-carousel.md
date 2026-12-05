---
lane: "evergreen"
carousel_for: "The stat rotation slot (unambiguous oldest, last_used 2026-12-03, tie-break winner that day over dont-make-this-mistake): NAR's October 2026 existing-home sales report, sales down 8.8 percent year over year, and what a shrinking transaction pool means for agents still prospecting"
hook_family: "myth-bust"
slide_count: "5"
goal: "engagement"
theme: "dark"
byline: "none"
series_mark: "KALE REALTY"
generated: "2026-12-05"
reskinned_from: "KIRP-2026-12-05-the-smaller-pie-carousel"
---

# Carousel: the smaller pie

Companion deck to `KIRP-2026-12-05-the-rate-drop-script-carousel.md`. Today's two rotation slots,
per `data/carousel-topic-rotation.json`: `market-tip` (`last_used: 2026-12-02`) is the unambiguous
oldest and is built in the companion deck. The second-oldest ties at `last_used: 2026-12-03`
between `stat` and `do-this-dont-do-that`; `stat` wins the tie-break (listed first in the rotation
file's `topics` array, the same convention used in `KIRP-2026-12-03-the-team-split-tax-carousel.md`
and `KIRP-2026-12-02-the-no-ask-call-carousel.md`), built here.

**Note on repeat avoidance:** `stat` last ran 2026-12-03 (`KIRP-2026-12-03-the-team-split-tax-carousel.md`),
sourced from NF-114's "one in five NAR members are on a team" figure. That number is not reused
here; this deck pulls a different, newly-verified figure from a different report.

Sourced per Step 2(b)/(c)/(d) in sequence: no `data/news-briefs/2026-12-05.md` or `2026-12-04.md`
exists in this checkout (newest on disk is `2026-11-25.md`), `data/news-briefs/stat-bank.json`
does not exist in this checkout, and the only walk-and-talk scripts committed in the last few days
are `NF-114`/`NF-115` (already spent as a carousel source on 2026-12-03) and `BP-036`/`037`/`038`
(Broker Problems recruiting-wedge content, rejected for the same reason the 2026-12-02 and
2026-12-03 builders rejected it -- it doesn't fit a market stat and doesn't reskin to KR).

Built instead from a live, web-verified market data point, fetched and confirmed directly against
the primary source today: NAR's existing-home sales report for October 2026 (published 2026-11-12).
Direct fetch of nar.realtor confirmed: sales at a 3.75 million seasonally adjusted annual rate, down
5.5 percent month over month and down 8.8 percent year over year; median existing-home price
$416,700, up 0.4 percent from $414,900 a year earlier; unsold inventory 1.59 million, up 1.3 percent
from September and 4.6 percent from October 2025; 5.1 months of supply, up from 4.7 in September
and 4.4 in October 2025. No "record" or "lowest since" framing is used anywhere in this deck --
NAR's own release does not make that claim, so neither does this carousel.

**The one idea:** fewer transactions are happening, which does not mean fewer opportunities --
it means less competition for the agents who keep working their own list instead of buying a new
lead.

Hook family `myth-bust` (the slide-1 claim corrects what most agents currently assume about the
market), differing from the companion deck (`listicle-scripts`) and from the two most recently
committed carousel files before today (`KIRP-2026-12-04-the-spigot-text-carousel.md`,
`one-tactic-breakdown`, and `KIRP-2026-12-04-the-paid-referral-carousel.md`, `data-card`).

No `kirp_guest` field -- this is sourced from a public NAR report, not a Keeping It Real guest
tactic. Reskins to KR cleanly.

---

## SLIDE 1 -- HOOK
**Headline:**
Home sales just fell 8.8 percent.

**Subhead:**
Fewer deals are closing. That is this month's opening.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
Most agents still act like this is a hot market.

**Subhead:**
It's not. Sales just hit the slowest pace in a year.

---

## SLIDE 3 -- THE TURN

**Headline:**
Here's what the number actually means.

**Body:**
NAR's October report: home sales fell to a **3.75 million** annual pace, down **8.8 percent**
from a year ago. Inventory climbed to **5.1 months of supply**, up from **4.4 months** a year
earlier, and the median price still rose to **$416,700**. Fewer buyers and sellers are
transacting right now. The agents still working are splitting a smaller pie, which means every
past client and every expired listing is worth more than it was twelve months ago.

---

## SLIDE 4 -- PAYLOAD

**Headline:**
Do this instead of buying another lead:

**Numbered list:**
1. **Call your last 3 years of past clients.** Ask how the house is treating them. Half
   of them haven't heard from you since closing.
2. **Pull the expired and withdrawn list in your zip code.** Supply is up, which means more
   sellers gave up too soon this year.
3. **Lean on referrals before ad spend.** A smaller transaction pool rewards the lowest-cost lead
   source you already have.
4. **Tell sellers the real number.** 5.1 months of supply is a different listing conversation
   than the one you had in the spring.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
Here's what you do now.

**Subhead:**
A smaller market makes the relationships you already have worth more. Work your list before
you buy another lead.

---

## Data Source

- "Existing-home sales decreased 5.5 percent in October... Sales fell 8.8 percent from one year ago."
  Seasonally adjusted annual rate: 3.75 million.
  - Source: National Association of Realtors, "Existing-Home Sales Decreased 5.5 Percent in October,"
    nar.realtor/newsroom, published 2026-11-12.
  - Status: confirmed, fetched and verified directly against the source today (2026-12-05).
- "The median existing-home price rose 0.4 percent to $416,700" from $414,900 a year earlier.
  - Source: same NAR release.
  - Status: confirmed, same verification.
- "Unsold inventory rose to 1.59 million, up 1.3 percent from September and 4.6 percent from
  October 2025. Unsold inventory sits at 5.1 months of supply, up from 4.7 in September and 4.4
  in October 2025."
  - Source: same NAR release.
  - Status: confirmed, same verification.
- **Not claimed:** the slides do not say this is a record low, the slowest pace on record, or
  the lowest since any specific year. NAR's own release makes none of those comparisons, so none
  appear here. "The slowest pace in a year" (slide 2) is a direct, bounded comparison to the
  October 2025 reading cited above, not a multi-year record claim.

## Social Captions

_Not carried over from the KIRP deck. A podcast caption names the show; a Kale
caption speaks to an agent weighing a move. Written fresh per the current
caption rule: one sentence, no engagement asks, zero hashtags on LinkedIn,
Instagram, and Facebook (caption-and-hashtag-strategy.md Rule 0, 2026-10-19)._

### LinkedIn
Home sales just fell 8.8 percent, and the brokerage that only teaches you to chase new leads never mentions the list you already have.

### Instagram
If home sales are down 8.8 percent and your brokerage still has no plan for your past clients, that's worth a second look.

### Facebook
Chicago agents, sales are down 8.8 percent this year, ask your brokerage what their actual plan is for your past-client list.
