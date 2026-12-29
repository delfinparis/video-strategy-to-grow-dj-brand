---
lane: "evergreen"
carousel_for: "Fannie Mae and Freddie Mac loosened condo insurance rules in March 2026 (ACV roof coverage allowed, $50,000 per-unit deductible cap), and the real effect is a shift of risk onto the unit owner's own HO-6 policy"
hook_family: "data-card"
slide_count: "5"
goal: "engagement"
theme: "dark"
byline: "none"
series_mark: "KALE REALTY"
generated: "2026-12-29"
reskinned_from: "KIRP-2026-12-29-the-deductible-nobody-reads-carousel"
---

# Carousel: the deductible nobody reads

Today's two rotation slots, per `data/carousel-topic-rotation.json`: `kirp-guest-tip` is the
unambiguous oldest (`last_used: 2026-12-26`), built as the companion deck,
`KIRP-2026-12-29-dont-tell-me-im-right-carousel.md`. The second-oldest ties at
`last_used: 2026-12-27` between `stat` and `dont-make-this-mistake`; `stat` wins the tie-break
(listed earlier in the rotation file's `topics` array, the same convention the 2026-12-28
routine used for `market-tip` vs `kirp-guest-tip`), built here.

Sourced per Step 2(b): no `data/news-briefs/2026-12-29.md` exists yet, so read yesterday's
(`2026-12-28.md`). Its "Today's stat tip" section carries a Fannie Mae / Freddie Mac condo
insurance rule change, sourced to HousingWire. Re-verifying at build time, per Rule 1, pulled
the full underlying article directly (not just the brief's one-paragraph summary):

"Fannie and Freddie's new rules change the playbook for condo buyers, sellers and managers
alike," HousingWire, contributor column by Sean Kent, senior vice president of insurance at
FirstService Residential, published 2026-06-24. The rules themselves took effect March 2026.
Two changes: associations can now use Actual Cash Value (ACV) coverage on roofs instead of
full replacement cost, and a $50,000 per-unit deductible cap gives insurers room to write a
policy that meets federal standards. The brief's one-line summary called this "insurance
flexibility," which is accurate as far as it goes, but the article itself is explicit that this
is not simply good news: "these changes should not be viewed as a relaxation of standards as
much as they are a redistribution of risk." Picking ACV over replacement cost can leave a
coverage gap that has to be funded from reserves or a special assessment, and the article says
the unit owner's own HO-6 policy "serves as the primary backstop" against that gap now. This
deck builds on that fuller, re-verified picture rather than the brief's shorter framing.

**The one idea:** the rule change does make it a little easier for some condo buildings to
qualify for Fannie/Freddie financing. It also quietly moves some of the insurance risk off the
association and onto the individual buyer's own policy. An agent who only tells a buyer "good
news, financing got easier" is leaving out the half of the story that protects that buyer.

Hook family `data-card` (the number drives the deck), differing from the companion deck
(`myth-bust`) and from the two most recently committed files before today
(`KIRP-2026-12-28-the-appeal-that-failed-carousel.md`, `one-tactic-breakdown`, and
`KIRP-2026-12-28-the-rehire-you-never-get-carousel.md`, `swap-list`).

No `kirp_guest` field -- sourced from a HousingWire contributor column, not a Keeping It Real
guest tactic. Reskins to KR cleanly.

---

## SLIDE 1 -- HOOK
**Headline:**
$50,000.

**Subhead:**
The new per-unit number buried in Fannie and Freddie's condo insurance rules.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
Fannie and Freddie just changed condo insurance rules.

**Subhead:**
The buyer's own policy is quietly doing more of the work now.

---

## SLIDE 3 -- THE TURN

**Headline:**
It's not a relaxation. It's a **transfer.**

**Body:**
In March 2026, Fannie Mae and Freddie Mac loosened two condo insurance rules: associations can
now use cheaper Actual Cash Value coverage on roofs instead of full replacement cost, and a
$50,000 per-unit deductible cap gives insurers room to write a policy that qualifies for
financing. HousingWire's insurance columnist Sean Kent says the real effect is a shift, not a
giveaway. The gap a cheaper roof policy leaves has to come from reserves, a special assessment,
or the owner's own coverage.

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
What to check before your next condo closing

**Numbered list:**
1. **Ask what roof coverage the building actually carries.** Actual Cash Value and replacement cost pay very differently after a claim.
2. **Pull the association's per-unit deductible.** It can now run up to $50,000 before a special assessment kicks in.
3. **Tell every condo buyer to get real HO-6 coverage.** It is the backstop now, not the extra.
4. **Ask about the reserve study before you market the unit.** A thin reserve plus a high deductible is the combination that stalls a loan at underwriting.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
The insurance got more flexible. The **risk** just moved.

**Subhead:**
Check the HO-6 policy before you check the price.

---

## Data Source

- **Claim:** "In March 2026, Fannie Mae and Freddie Mac changed condo insurance standards to
  allow Actual Cash Value coverage on roofs and a $50,000 per-unit deductible cap."
  - Source: "Fannie and Freddie's new rules change the playbook for condo buyers, sellers and
    managers alike," HousingWire, contributor column by Sean Kent, senior vice president of
    insurance at FirstService Residential, published 2026-06-24. HousingWire flags contributor
    columns as not necessarily reflecting its own editorial department's view; the factual
    claims about the rule change itself are what's used here, not the author's opinion framing.
    https://www.housingwire.com/articles/fannie-freddie-condo-rules/
  - Who was measured: not a survey. A description of a federal agency policy change, reported
    by a named industry professional.
  - Status: confirmed, fetched directly 2026-12-29.
- **Claim:** "Picking ACV over replacement cost can leave a coverage gap funded from reserves or
  a special assessment, and the owner's HO-6 policy is now the primary backstop."
  - Source: same article as above. Direct quotes: "there is the potential for a coverage gap
    that will need to be funded out of reserves" and HO-6 coverage "serves as the primary
    backstop."
  - Status: confirmed, fetched directly 2026-12-29.
- **Claim:** "These changes should not be viewed as a relaxation of standards as much as they
  are a redistribution of risk."
  - Source: same article, direct quote from Sean Kent.
  - Status: confirmed, fetched directly 2026-12-29.
- **Fabrication audit:** the article does not state what the per-unit deductible cap replaced,
  so this deck never claims the new $50,000 figure is looser or stricter than a prior number,
  only that it now exists and gives insurers room to write a compliant policy. No causal claim
  about specific loan outcomes is made beyond what the article itself states (a "better
  opportunity to qualify," not a guarantee).

## Social Captions

_Written fresh for Kale, not carried over from the KIRP deck. Zero hashtags on LinkedIn,
Instagram, and Facebook per the current caption rule (`docs/caption-and-hashtag-strategy.md`
Rule 0, 2026-10-19), which overrides the older 3-5 hashtag guidance. One sentence each, no em
dashes, no engagement ask, aimed at an agent weighing whether their current brokerage actually
keeps them current on rule changes like this one._

### LinkedIn
New Fannie and Freddie condo rules just moved real insurance risk onto buyers, worth asking whether your brokerage trains you to catch that before closing.

### Instagram
Chicago agents, if nobody at your brokerage mentioned the new condo insurance rules yet, that is the kind of gap that costs you a deal at underwriting.

### Facebook
A new federal condo insurance rule change just shifted real risk onto buyers, and most agents will not hear about it from their own office.
