---
lane: "evergreen"
carousel_for: "ST-0041 (data/stupid-things.md, Pricing and listing-appointment integrity): the agent who answers 'what do you do for your commission' by listing the lockbox and the MLS instead of the pricing, prep, marketing, and negotiation that actually earns the fee"
hook_family: "swap-list"
slide_count: "5"
goal: "engagement"
theme: "dark"
byline: "none"
series_mark: "KALE REALTY"
generated: "2026-12-22"
reskinned_from: "KIRP-2026-12-22-the-two-columns-carousel"
---

# Carousel: the two columns

Today's two rotation slots, per `data/carousel-topic-rotation.json`: `do-this-dont-do-that`
is the unambiguous oldest (`last_used: 2026-12-19`), built here. The second-oldest ties at
`last_used: 2026-12-20` between `market-tip` and `kirp-guest-tip`; `market-tip` wins the
tie-break (listed first of the two in the rotation file's `topics` array, the array-order
convention this engine's prior builds have used -- see `KIRP-2026-12-20-the-seven-minute-plan-
carousel.md` and `KIRP-2026-12-21-the-affordability-wall-carousel.md`), built as the companion
deck, `KIRP-2026-12-22-the-inventory-reversal-carousel.md`. `stat` and `dont-make-this-mistake`
were both used 2026-12-21 and are not in play today.

Sourced per Step 2(d): checked today's (none exists yet) and yesterday's (`2026-12-21.md`)
news briefs' Realtor Tips options first -- ST-0001 (overpricing), ST-0014 (disappearing after
closing), and ST-0017 (vanishing before closing) have each already run multiple times on this
surface. Ran `python3 scripts/stupid_things.py pick --count 45 --stdout` and cross-checked
every returned ID against every `ST-00\d\d` mention already shipped in `scripts/carousels/`.
ST-0056, ST-0010, ST-0052, ST-0005, and ST-0066 (the next five picks) have all already run.
ST-0041 (the commission-answer two columns) has never run -- zero hits for "ST-0041",
"two columns," "column one," or "lockbox isn't your value" across the carousels directory.

ST-0041 ships `receipt: needed` in the bank. No sourced number is used anywhere in this deck;
the fix is a positioning argument (what actually justifies a commission versus what every agent
already has), not a statistic, so there is nothing to source and nothing to fabricate.

**The one idea:** a seller who hears "I'll put it in the MLS and add a lockbox" when they ask
what they're paying for just learned your fee is negotiable, because that answer describes
what every agent does, not what a good one does. Hook family `swap-list` (the deck is literally
the wrong-answer/right-answer two columns), last used `KIRP-2026-12-11-the-untracked-pipeline-
carousel.md`; differs from today's companion (`data-card`) and from the most recent files
committed before today (`KIRP-2026-12-21-the-affordability-wall-carousel.md`, `myth-bust`, and
`KIRP-2026-12-21-the-four-hour-lead-carousel.md`, `mirror`).

No `kirp_guest` field -- sourced from this repo's own stupid-things bank, not a Keeping It Real
guest tactic. Reskins to KR cleanly.

---

## SLIDE 1 -- HOOK
**Headline:**
A lockbox isn't your value.

**Subhead:**
Here's the answer that actually earns your fee.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
Most agents answer the commission question wrong.

**Subhead:**
They list the tools. Sellers are asking about the work.

---

## SLIDE 3 -- THE TURN

**Headline:**
There are two columns, and most agents only know one.

**Body:**
Column one is the plumbing every licensed agent has: the MLS listing, the lockbox, the yard
sign, an open house. Table stakes, not a pitch. Column two is the work only a good agent does:
pricing that nets the most money instead of the most compliments, prep and staging that move
both days on market and the final number, marketing that creates competing demand instead of
waiting for it to show up, and negotiation that protects that number once offers land. When a
seller asks what they're paying for and you answer with column one, you just told them to go
find the cheapest version of column one.

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
Answer with column two

**Numbered list:**
1. **Name column one fast, then leave it.** "Every agent will put it in the MLS, add a lockbox, and run an open house. That's not what you're hiring me for."
2. **Lead with pricing.** "I price to the data, not to win the appointment, so it sells once instead of sitting and getting cut."
3. **Name the marketing.** "My job is creating competing offers, not waiting around for one to show up."
4. **Name the negotiation.** "Once offers come in, I'm the one protecting the number you actually walk away with."

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
Sell the work, not the lockbox.

**Subhead:**
That's the line that actually survives a fee conversation.

---

## Data Source

- **Claim:** none. This deck makes a positioning argument (what justifies a commission versus
  what every licensed agent already has), not a statistical one.
- No percentage, dollar figure, or numeric claim appears anywhere in this deck. ST-0041's bank
  entry ships `receipt: needed`, and the fix here is the two-column reframe itself, not a number.

## Social Captions

_Written fresh for Kale, not carried over from the KIRP deck. Zero hashtags on LinkedIn,
Instagram, and Facebook per the current caption rule (`docs/caption-and-hashtag-strategy.md`
Rule 0, 2026-10-19). One sentence each, no em dashes, no engagement ask._

### LinkedIn
The work that earns a commission has nothing to do with the split your brokerage takes for a lockbox every agent already has.

### Instagram
Every agent has the MLS and a lockbox, so ask yourself why your split is paying for them twice.

### Facebook
If your brokerage's pitch to you sounds like column one, tools everyone already has, that is the split costing you money for nothing extra.
