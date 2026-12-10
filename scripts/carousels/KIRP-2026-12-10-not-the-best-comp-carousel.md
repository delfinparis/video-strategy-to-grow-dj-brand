---
lane: "podcast"
carousel_for: "Allison Zimmerman's (Cooke Residential, Triangle NC) script for the moment a seller cites a neighbor's higher sale price, from her 2026-12-09 episode, sourced via scripts/kirp_source.py"
hook_family: "one-tactic-breakdown"
slide_count: 5
goal: "engagement"
generated: "2026-12-10"
theme: "dark"
kirp_guest: true
guest_photo: "assets/guest-photos/2026-12-09_item9149_Allison-Zimmerman.jpg"
---

# Carousel: not the best comp

Today's two rotation slots, per `data/carousel-topic-rotation.json`: `kirp-guest-tip`
(`last_used: 2026-12-07`) is the unambiguous oldest and is built here. The second-oldest ties at
`last_used: 2026-12-08` between `stat` and `do-this-dont-do-that`; `stat` wins the tie-break
(listed first of the two in the rotation file's `topics` array, the same array-order convention
this engine's prior builds have used, e.g. `KIRP-2026-12-09-the-smaller-check-carousel.md`),
built as the companion deck, `KIRP-2026-12-10-the-unclear-plan-carousel.md`.

Sourced per Step 2(a): `KIR_REPO=../keeping-it-real-content-system python3 scripts/kirp_source.py`
picked the newest unused episode, **Allison Zimmerman** (aired 2026-12-09, episode stem
`2026-12-09_item9149_Allison-Zimmerman`), downloaded her headshot to
`assets/guest-photos/2026-12-09_item9149_Allison-Zimmerman.jpg`, and recorded the episode in
`data/kirp-carousel-state.json`.

The script's printed "industry expert" quote turned out to be a cleaned composite of two
separate, non-adjacent transcript lines ([00:05:03] and [00:05:16]), not a single verbatim
sentence, so this deck does not use it. Read the transcript directly instead
(`data/transcripts/2026-12-09_item9149_Allison-Zimmerman.txt` in the KIR repo) and built the deck
around the one passage that is cleanly verbatim and self-contained: Zimmerman's answer when a
seller points at a neighbor's sale price (00:26:07-00:26:58). In the full exchange the seller's
neighbor sold for $600,000 and the seller wants $650,000; Zimmerman walks the real differences
(square footage, garage size, lot size) before landing the line: "Just because it's your
neighbor doesn't make it the very best comp. A comp certainly, but not the best."
[00:26:48-00:26:54].

Correction: `kirp_source.py`'s metadata lists her company as "Cook Residential," but she spells it
out twice on air ("cook with an e," [00:42:33] and [00:42:39]) and her own site confirms it:
Cooke Residential / Cooke Property, Broker-in-Charge Allison C. Zimmerman
(cookeresidential.com, verified by direct fetch today). Corrected to "Cooke Residential"
everywhere in this deck.

**The one idea:** when a seller cites the neighbor's number, the fix isn't to argue the market or
cave to the price. It's to name the actual differences between the two houses out loud, then say
the line that reframes the neighbor's sale as a comp, not THE comp.

Hook family `one-tactic-breakdown` (the deck isolates one named, repeatable script), differing
from today's companion deck (`data-card`) and from the two most recently committed carousel files
before today (`KIRP-2026-12-09-the-credit-not-the-cut-carousel.md`, `myth-bust`, and
`KIRP-2026-12-09-the-smaller-check-carousel.md`, `mirror`).

Guest socials not yet in `data/guest-socials.json` under Zimmerman's name as of this build;
Step 6 verification (handle lookup, written back to that file) is run separately before any
guest tag goes out, since tagging isn't part of this deck's own slide copy.

`kirp_guest: true` -- a named guest's own verbatim client-conversation script is the entire
content of this deck. Does not reskin to KR; the companion deck carries a fresh KR topic
instead, per `reskin_kr.py` exit 2.

---

## SLIDE 1 -- HOOK
**Headline:**
Your seller wants the neighbor's price.

**Subhead:**
Here's the exact answer a top producer gives back.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
A seller says the neighbor got $600,000. Now they want $650,000.

**Subhead:**
Most agents either argue with that number or just go along with it.

---

## SLIDE 3 -- THE TURN

**Headline:**
There's a script for this exact moment.

**Body:**
Allison Zimmerman, owner and broker in charge at Cooke Residential and a top 1% producer in North Carolina's Triangle region, does neither. She walks the seller through the real differences first: square footage, garage size, lot size. Then she says the line out loud. **"Just because it's your neighbor doesn't make it the very best comp. A comp certainly, but not the best."** The seller stops arguing with the market and starts looking at the actual house.

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
Say this when a seller cites the neighbor's sale

**Numbered list:**
1. **Pull the real differences first.** Square footage, garage size, lot size, condition: specifics, not a feeling.
2. **Walk the seller through them before the number.** The differences come first. The price comes second.
3. **Name the comp for what it is.** "A comp, certainly. Not the best."
4. **Let the real number do the arguing.** Not you.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
Every comp is a comp. Not every comp is the best one.

**Subhead:**
Show the seller the difference before you argue about the price.

---

## Data Source

- **Quote:** "Just because it's your neighbor doesn't make it the very best comp. A comp certainly, but not the best."
  - Source: Keeping It Real Podcast, episode aired 2026-12-09, guest Allison Zimmerman (Owner and Broker in Charge, Cooke Residential, North Carolina's Triangle region), transcript timestamp 00:26:48-00:26:54, `data/transcripts/2026-12-09_item9149_Allison-Zimmerman.txt` in the `keeping-it-real-content-system` repo.
  - Status: confirmed, checked directly against the transcript today, 2026-12-10.
- **Context (not quoted):** the $600,000 neighbor sale / $650,000 ask is the episode's own illustrative example from Zimmerman's answer (00:26:07-00:26:41), not a market statistic requiring independent sourcing. Slide 4's numbered-list language is this deck's own paraphrase of the technique, not a second verbatim quote.
- No other numeric or statistical claim appears anywhere in this deck.

## Social Captions

### LinkedIn
Allison Zimmerman, a top 1% producer in North Carolina's Triangle region, has a script for the seller who points at the neighbor's sale price.

### Instagram
If a seller says "my neighbor got more," the fix isn't to argue, it's to name the actual differences between the two houses first.

### Facebook
Top producer Allison Zimmerman's answer when a seller cites the neighbor's sale: a comp, certainly, but not the best one.
