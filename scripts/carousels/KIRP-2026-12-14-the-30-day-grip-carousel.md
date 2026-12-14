---
lane: "podcast"
carousel_for: "D.J. Paris's own '30 day grip' system for keeping a deal from falling apart after it goes under contract, from his 2026-07-27 Coffee Talks with D.J. episode, sourced via scripts/kirp_source.py"
hook_family: "insider-drop"
slide_count: 5
goal: "engagement"
generated: "2026-12-14"
theme: "dark"
kirp_guest: true
guest_photo: "assets/guest-photos/2026-07-27_item8548_Coffee-Talks-with-D.J..png"
---

# Carousel: the 30 day grip

Today's two rotation slots, per `data/carousel-topic-rotation.json`: `do-this-dont-do-that`
(`last_used: 2026-12-11`) is the unambiguous oldest, built as the companion deck
(`KIRP-2026-12-14-the-anonymous-caller-carousel.md`). The second-oldest ties at
`last_used: 2026-12-12` between `dont-make-this-mistake` and `kirp-guest-tip`. This build
resolves the tie to `kirp-guest-tip`: `scripts/kirp_source.py` was run first (per Step 2a) to
check the archive wasn't exhausted before the tie-break was decided, and it already recorded an
episode by the time the distinction was noticed, the same situation and the same resolution
noted in `KIRP-2026-12-12-what-ai-doesnt-know-carousel.md`. `dont-make-this-mistake` remains the
sole oldest entry for tomorrow's build.

Sourced per Step 2(a): `KIR_REPO=../keeping-it-real-content-system python3 scripts/kirp_source.py`
picked the newest unused episode, a **Coffee Talks with D.J.** segment (aired 2026-07-27,
episode stem `2026-07-27_item8548_Coffee-Talks-with-D.J.`) in which D.J. Paris is himself the
guest, downloaded his photo to
`assets/guest-photos/2026-07-27_item8548_Coffee-Talks-with-D.J..png`, and recorded the episode
in `data/kirp-carousel-state.json`. Checked `scripts/carousels/` first for "30 day grip," "Day
Zero," "Tuesday Pulse," and "Wobble Window" -- no prior hit.

**Judgment call, noted rather than made silently:** the quoted person is D.J. Paris, not a
third-party Keeping It Real guest, so the usual relationship-risk reason for `kirp_guest: true`
(protecting a guest's credit) doesn't technically apply here -- D.J. is also the Kale Realty
exec these decks represent. `kirp_guest` is still set `true` per CLAUDE.md's literal rule
("set it true whenever a real person is named or quoted") and the instruction that it is the
single highest-stakes field in the file; this build errs toward the documented safe default
rather than carving out an exception on its own judgment. Practical effect: `reskin_kr.py` will
exit 2 on this deck and the companion KR slot gets a freshly authored topic instead, per Step 5.

**The one idea:** the deal agents lose the most money on isn't the one that never gets an
offer. It's the one that goes under contract and then quietly falls apart during escrow,
because nobody owned the 30 days between acceptance and closing. D.J.'s fix is three
scheduled touches, not more hustle.

Hook family `insider-drop` (the deck's content is a working system D.J. runs himself, not a
market stat or a tip from someone else), differing from today's companion deck (`mirror`) and
from the most recent carousel file committed before today
(`KIRP-2026-12-13-the-pipeline-you-stopped-working-carousel.md`, `swap-list`).

Guest is D.J. Paris himself, so Step 6 (guest handle verification) does not apply -- there is no
third-party social handle to verify or tag.

`kirp_guest: true` -- see the judgment-call note above. Does not reskin to KR; the companion
deck carries a fresh KR topic instead, per `reskin_kr.py` exit 2.

---

## SLIDE 1 -- HOOK
**Headline:**
Your most expensive deal dies in escrow.

**Subhead:**
D.J. Paris's 30 day system that stops it.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
**"You go first. You call before they call you."**

**Subhead:**
D.J. Paris, Keeping It Real, on the deals that fall apart after they're already won.

---

## SLIDE 3 -- THE TURN

**Headline:**
The deal doesn't die at the offer. It dies in the 30 days after.

**Body:**
Most agents relax once a deal goes under contract. D.J. Paris built the opposite habit after watching too many clients go quiet during escrow: inspection surprises, appraisal gaps, a lender who needs one more document, a buyer refreshing their email at midnight. **"The deal you lose in escrow is actually the most expensive deal you'll ever lose."** His fix isn't working harder. It's calling first, on a schedule, before the client has a reason to call you.

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
D.J.'s 30 day grip, the three calls

**Numbered list:**
1. **Make the Day Zero call within 24 hours of mutual acceptance.** Set expectations for the next month before anyone has a reason to worry.
2. **Run a Tuesday Pulse every week of the escrow period.** One standing check-in with everyone touching the deal so nothing goes quiet for days at a time.
3. **Name the Wobble Window out loud, before it hits.** Inspection and appraisal are the two moments deals actually wobble. Get ahead of each one instead of reacting to the call.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
Go first. Call before they call you.

**Subhead:**
The cheapest deal you win all year is the one you already have.

---

## Data Source

- **Quote:** "The deal you lose in escrow is actually the most expensive deal you'll ever lose."
  - Source: Keeping It Real Podcast, Coffee Talks with D.J. segment aired 2026-07-27, D.J. Paris (VP of Business Development, Kale Realty), timestamp [00:05:02] as printed by `scripts/kirp_source.py`.
  - Status: confirmed as printed by the sourcing script.
- **Quote:** "You go first. You call before they call you."
  - Source: same episode, timestamp [00:06:49] as printed by `scripts/kirp_source.py`.
  - Status: confirmed as printed by the sourcing script.
- Two further lines printed by the sourcing script ("The cheapest deal you win all year is the one you already have." and "Going first is the entire thing.") were not inside quote marks and carried no timestamp, so they are treated as the episode summary's own paraphrase, not verbatim quotes. The slide 5 subhead uses the first of those lines as an unquoted editorial takeaway, not a direct quotation.
- No numeric or statistical claim appears anywhere in this deck.

## Social Captions

### LinkedIn
D.J. Paris says the deal that costs you the most is the one that falls apart in escrow, not the one that never gets an offer.

### Instagram
Most deals don't die at the offer, they die in the 30 days after, here's the call schedule that keeps that from happening.

### Facebook
D.J. Paris's rule after years of Keeping It Real interviews, you go first and call before the client has a reason to worry.
