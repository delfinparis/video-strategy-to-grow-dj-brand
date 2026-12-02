---
lane: "podcast"
carousel_for: "The kirp-guest-tip rotation slot: Chris Linsell's episode (aired 2026-11-30), his tactic of calling past clients for a non-salesy reason instead of waiting for a referral ask"
hook_family: "one-tactic-breakdown"
slide_count: 5
goal: "engagement"
generated: "2026-12-02"
theme: "dark"
kirp_guest: true
guest_photo: "assets/guest-photos/2026-11-30_item9110_Chris-Linsell.jpg"
---

# Carousel: the no-ask call

Today's two rotation slots, per `data/carousel-topic-rotation.json`: the unambiguous oldest is
`kirp-guest-tip` (`last_used: 2026-11-29`), built here. The second-oldest ties at
`last_used: 2026-11-30` between `market-tip` and `do-this-dont-do-that`; resolved to `market-tip`
(listed first in the rotation file, same tie-break convention used in
`KIRP-2026-12-01-the-silence-before-closing-carousel.md` and
`KIRP-2026-11-30-the-concession-nobody-asked-for-carousel.md`), built in the companion deck
`KIRP-2026-12-02-the-record-low-window-carousel.md`. `do-this-dont-do-that` is the skipped tie
option.

Sourced per Step 2(a): `KIR_REPO=../keeping-it-real-content-system python3 scripts/kirp_source.py`
returned Chris Linsell's episode (`2026-11-30_item9110_Chris-Linsell`, aired 2026-11-30), newest
unused in `data/kirp-carousel-state.json`. The headshot downloaded to
`assets/guest-photos/2026-11-30_item9110_Chris-Linsell.jpg` and the episode is now recorded as
used in the state file.

**The one idea:** past clients don't need a sales reason to hear from you. Pick a non-salesy
reason -- you drove by their house, a house near them just sold -- and call.

Hook family `one-tactic-breakdown` (the single reconnection move, broken into the exact words),
differing from the companion deck (`data-card`) and from the most recently committed carousel
files before today (`KIRP-2026-12-01-the-silence-before-closing-carousel.md`, `mirror`, and
`KIRP-2026-12-01-the-repeat-business-gap-carousel.md`, `sacred-cow`).

`kirp_guest: true` -- this is Chris Linsell's own tactic and quote, credited by name. Does
**not** reskin to KR; a fresh KR topic is built instead per Step 5.

### Guest socials (Step 6)

Not in `data/guest-socials.json`. Verified in this order of trust, per the standard:

- The episode's own analysis record (`keeping-it-real-content-system/data/analysis/2026-11-30_item9110_Chris-Linsell_analysis.json`)
  carries no links, bio URL, or handle -- only name, title, company, and location.
- The transcript (`data/transcripts/2026-11-30_item9110_Chris-Linsell.txt` in the KIR repo) was
  checked for the guest stating a handle on air; none is said.
- No show-notes page with outbound links for this episode was reachable to check next.
- Web search for "Chris Linsell" turns up a different, well-documented real estate-marketing
  Chris Linsell (Director of Content at Luxury Presence, former Senior Writer at The Close,
  Inman Marketing All-Star), whose bio does not mention "The Mitten Group" or Traverse City.
  Search for "The Mitten Group" / "The Mitten Real Estate Group" in Traverse City confirms that
  brokerage exists, but its agent rosters found today (TJ Shimek, Aubrey Vandemark, Casey Clark,
  Tyler Baer, Sam Flamont) do not include a Chris Linsell, and nothing found ties the Luxury
  Presence Chris Linsell to that brokerage either. The two bios conflict (CMO at a Traverse City
  brokerage vs. Director of Content at a different company) and nothing seen today proves they
  are the same person or resolves which bio is current.

**Per the standard: never guess a handle.** No platform is tagged. Every platform below is left
VERIFY before posting. Writing this back to `data/guest-socials.json` now with the ambiguity
noted, so the next deck that sources Chris Linsell does not repeat this search from zero.

- Instagram: VERIFY before posting
- TikTok: VERIFY before posting
- LinkedIn: VERIFY before posting
- Facebook: VERIFY before posting

---

## SLIDE 1 -- HOOK
**Headline:**
You don't need a reason to call them.

**Subhead:**
A Keeping It Real guest's script for reaching past clients with zero ask attached.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
Most agents only call past clients when they need something.

**Subhead:**
A referral, a review, a listing. That's exactly why the call feels like work to make.

---

## SLIDE 3 -- THE TURN

**Headline:**
Here's the swap.

**Body:**
Keeping It Real guest Chris Linsell, Chief Marketing Officer at The Mitten Group in Traverse
City, Michigan, says the fix is picking a reason that has nothing to do with business. His own
line: "I drove by your house and was just thinking about you. How's the house?" No ask, no
pitch, just a reason to be in touch. He also revisits a past client's old saved search before
calling -- if it's still active, that's the opening to bring up new listings that match it.

---

## SLIDE 4 -- PAYLOAD

**Headline:**
How to make the call:

**Numbered list:**
1. **Pick a non-salesy reason first.** Driving by their old house, a sale nearby, a holiday.
   Anything that isn't "do you have any referrals for me."
2. **Say this, almost word for word.** "I drove by your house and was just thinking about you.
   How's the house?"
3. **Check their old saved search before you hang up.** If it's still active, you now have a
   second, real reason to follow up: new listings that match it.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
Here's what you do now.

**Subhead:**
Pick one past client today and call them with nothing to ask for.

---

## Data Source

- "I drove by your house and was just thinking about you. How's the house?"
  - Source: Chris Linsell, Keeping It Real episode `2026-11-30_item9110_Chris-Linsell`, [34:00],
    verbatim from the transcript.
  - Who was measured: direct guest quote.
  - Status: confirmed.
- "Chris Linsell is Chief Marketing Officer at The Mitten Group, based in Traverse City,
  Michigan"
  - Source: Keeping It Real episode record (`2026-11-30_item9110_Chris-Linsell`), the show's own
    guest intake for the aired episode.
  - Who was measured: D.J.'s direct, named-guest observation from his own podcast (Rule 1,
    source 2).
  - Status: confirmed as recorded by the show; see the Guest socials note above on the separate,
    unresolved question of which public "Chris Linsell" this is online.
- "Revisit saved searches for past clients to identify potential new leads or referrals"
  - Source: same episode record, [39:00].
  - Status: confirmed.

**Guest credit, not a Kale endorsement.** Chris Linsell's tactic and quote are credited to him by
name. Nothing here implies he endorses Kale Realty or D.J.'s recruiting.

## Social Captions

### LinkedIn
A Keeping It Real guest never asks past clients for a referral, he just says he was thinking about them.

### Instagram
Real estate agents, the next call to a past client does not need a reason tied to business at all.

### Facebook
Chicago agents, call one past client today and tell them you were just thinking about them, nothing else.

### TikTok
Agents, stop waiting for a referral reason to call your past clients, here is the exact line to use instead. #RealEstateAgent #RealtorTips

### YouTube Shorts
**Title:** The Call Script With Zero Ask Attached

Call a past client today and tell them you were just thinking about them, that is the whole script. #RealEstateAgent #RealEstateCareer
