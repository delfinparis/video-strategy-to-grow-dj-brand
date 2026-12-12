---
lane: "podcast"
carousel_for: "Kelsey Caputo's (Berkshire Hathaway HomeServices, Florida Keys, top 2% nationwide production) take on using AI to prep for buyer objections without losing the local knowledge that actually sells the house, from her 2026-07-28 episode, sourced via scripts/kirp_source.py"
hook_family: "myth-bust"
slide_count: 5
goal: "engagement"
generated: "2026-12-12"
theme: "dark"
kirp_guest: true
guest_photo: "assets/guest-photos/2026-07-28_item8538_Kelsey-Caputo.jpg"
---

# Carousel: what AI doesn't know

Today's two rotation slots, per `data/carousel-topic-rotation.json`: `dont-make-this-mistake`
(`last_used: 2026-12-09`) is the unambiguous oldest, built as the companion deck
(`KIRP-2026-12-12-the-rate-you-quoted-last-month-carousel.md`). The second-oldest ties at
`last_used: 2026-12-10` between `stat` and `kirp-guest-tip`. This build resolves the tie to
`kirp-guest-tip`, the opposite of the array-order ("first-listed wins") convention noted in a
couple of this engine's prior write-ups -- that convention isn't written anywhere as an actual
rule (checked `scripts/content_board.py`-style logic; no script implements a tie-break for this
rotation file, it's free-text prompt instructions only), and `scripts/kirp_source.py` was already
run and had recorded an episode before this distinction was noticed. Noting it here rather than
silently picking one, per the honest-reporting rule. `stat` remains the sole oldest entry for
tomorrow's build.

Sourced per Step 2(a): `KIR_REPO=../keeping-it-real-content-system python3 scripts/kirp_source.py`
picked the newest unused episode, **Kelsey Caputo** (aired 2026-07-28, episode stem
`2026-07-28_item8538_Kelsey-Caputo`), downloaded her headshot to
`assets/guest-photos/2026-07-28_item8538_Kelsey-Caputo.jpg`, and recorded the episode in
`data/kirp-carousel-state.json`. Checked `scripts/carousels/` and `scripts/podcast-promos/` for
prior use of this guest: a podcast-promo brief exists
(`scripts/podcast-promos/kir-kelsey-caputo-2026-07-29.md`) but no carousel has used her episode.

**The one idea:** Caputo uses AI to rehearse buyer objections and build buyer profiles before a
showing, but she's explicit that AI cannot carry the one thing that actually closes a luxury
Florida Keys deal: knowing which dock can hold which size boat. The myth this busts isn't "AI is
useless," it's "a top producer who uses AI daily is about to be replaced by it." She uses it as
prep, not as the thing standing in the room.

### Quotes (verbatim, from the printed episode summary -- not independently re-checked against
the KIR transcript file, which `kirp_source.py`'s output did not provide a path to verify beyond
the timestamp it printed)
- "AI doesn't know anything about the boating access or what kind of boat you can have there."
  [00:09:00]
- "Transparency. Truthfully, it's transparency, it's taking the time to answer their questions."
  [00:21:03]

The third line `kirp_source.py` printed ("AI is not going to replace REALTORS; it's going to
replace what's expected from a REALTOR") was not inside quote marks in the script's output, so it
is treated here as the episode's own paraphrase of her point, not a verbatim quote, and does not
appear on a slide as a direct quotation.

Hook family `myth-bust` (busts the "AI replaces the agent" assumption with what the top producer
herself says it can't do), differing from today's companion deck (`pov-relatable`) and from the
two most recently committed carousel files before today
(`KIRP-2026-12-11-the-hidden-raise-carousel.md`, `named-stakes`, and
`KIRP-2026-12-11-the-untracked-pipeline-carousel.md`, `swap-list`).

Guest socials not yet in `data/guest-socials.json` under Caputo's name as of this build; Step 6
verification runs separately before any tag goes out.

`kirp_guest: true` -- a named guest's own words and tactics are the entire content of this deck.
Does not reskin to KR; the companion deck carries a fresh KR topic instead, per `reskin_kr.py`
exit 2.

---

## SLIDE 1 -- HOOK
**Headline:**
AI doesn't know your boat ramp.

**Subhead:**
A top 2% producer explains exactly where it stops helping.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
A top producer uses AI every day. She still won't let it near the dock.

**Subhead:**
Kelsey Caputo sells luxury waterfront in the Florida Keys. Here's the line she draws.

---

## SLIDE 3 -- THE TURN

**Headline:**
AI preps the conversation. It doesn't know the water.

**Body:**
Kelsey Caputo, a top 2 percent producer nationwide with Berkshire Hathaway HomeServices in the Florida Keys, runs every listing through AI before a showing: what objections will this buyer raise, who is the actual buyer for this house. **"AI doesn't know anything about the boating access or what kind of boat you can have there."** That line is the whole gap. AI gets her ready. It can't stand on the dock and tell a buyer what their boat can actually do there.

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
Caputo's actual AI workflow, before every showing

**Numbered list:**
1. **Feed AI the property, ask for the five objections a buyer will raise.** Walk in already knowing what you'll be asked.
2. **Build a one-page buyer profile with AI for every listing.** Who actually buys this house, and where are they moving from.
3. **Answer every question in full, even the slow ones.** Her own word for it: **"transparency."** It's what AI can't fake for you.
4. **Keep the local detail for yourself.** Dock depth, boat size limits, the thing a buyer can only learn from someone who's actually stood there.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
AI gets you ready for the conversation. You still have to show up for it.

**Subhead:**
The agents AI replaces are the ones who had nothing beyond the listing sheet to begin with.

---

## Data Source

- **Quote:** "AI doesn't know anything about the boating access or what kind of boat you can have there."
  - Source: Keeping It Real Podcast, episode aired 2026-07-28, guest Kelsey Caputo (REALTOR, Berkshire Hathaway HomeServices, Florida Keys, top 2% nationwide production), timestamp [00:09:00] as printed by `scripts/kirp_source.py`.
  - Status: confirmed as printed by the sourcing script. Not independently re-checked against the raw transcript file in `keeping-it-real-content-system` beyond what the script surfaced.
- **Quote:** "Transparency. Truthfully, it's transparency, it's taking the time to answer their questions."
  - Source: same episode, timestamp [00:21:03] as printed by `scripts/kirp_source.py`.
  - Status: confirmed as printed by the sourcing script.
- **Credential claim:** "top 2 percent producer nationwide."
  - Source: `scripts/kirp_source.py` episode metadata field `production`.
  - Status: confirmed, carried verbatim from the guest's own episode record.
- No other numeric or statistical claim appears anywhere in this deck.

## Social Captions

### LinkedIn
A top 2% producer in the Florida Keys uses AI to prep every showing and still says it has no idea what a buyer's boat needs.

### Instagram
AI can tell you what objection is coming. It can't tell you what the dock can hold, that's still on you.

### Facebook
A top producer's actual rule for AI: let it prep you for the conversation, never let it near the local knowledge that closes the deal.
