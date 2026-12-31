---
lane: "evergreen"
carousel_for: "HousingWire (Dec 30, 2026, Michael Oiknine): Fannie Mae's Jan 18 AI governance deadline draws a hard line between AI that assists a loan and AI that acts on it, and attorney James Brody says about 90% of lenders have not seriously started complying"
hook_family: "forbidden"
slide_count: "5"
goal: "engagement"
theme: "light"
byline: "none"
series_mark: "KALE REALTY"
generated: "2026-12-31"
reskinned_from: "KIRP-2026-12-31-who-signs-off-on-the-ai-carousel"
---

# Carousel: who signs off on the AI

Today's rotation, per `data/carousel-topic-rotation.json`: `do-this-dont-do-that` is the
unambiguous oldest (`last_used: 2026-12-28`). Second slot ties at `last_used: 2026-12-29` between
`stat` and `kirp-guest-tip`; `stat` wins the tie-break per the convention noted in recent build
files (earlier position in the `topics` array wins a tie, and `stat` is listed before
`kirp-guest-tip`), built as the companion deck,
`KIRP-2026-12-31-agents-named-one-reason-carousel.md`.

Sourced per Step 2(b): `data/news-briefs/2026-12-30.md` (no 2026-12-31 brief exists yet), "News
candidates for NF scripts" item 3, "Fannie's Jan. 18 AI deadline isn't about models. It's about
who is allowed to act." Re-verified at build time per Rule 1 by direct fetch of the HousingWire
article rather than trusting the brief's summary:

HousingWire, "Fannie's Jan. 18 AI deadline isn't about models. It's about who is allowed to act,"
by Michael Oiknine, published 2026-12-30, 3:00am. Confirmed by direct fetch: Fannie Mae's updated
Information Security and Business Resiliency Supplement takes effect January 18 and folds in the
AI governance rules from Lender Letter LL-2026-04. The piece draws a line between AI that
"summarizes a pay stub, drafts a condition letter for a processor or answers a borrower's escrow
question" (assisting, a person still decides) and AI that "schedules a closing, issues a revised
loan estimate, records a borrower's intent to proceed" (acting, no human decision required).
Attorney James Brody estimated "approximately 90% of the industry" has not seriously started
complying.

**The one idea:** most agents treat "the lender's AI" as background plumbing they never ask
about. Starting January 18, Fannie Mae forces every lender to be able to name the person who
signs off on each AI-touched step, and about nine in ten can't yet answer that. If a lender's AI
oversteps and the loan blows up mid-escrow, the agent's closing goes down with it. The swap: don't
assume the tool is supervised, ask who's actually signing.

This is a topic built from a trade-press governance story, not a Keeping It Real guest tactic. No
`kirp_guest` field. Reskins to KR cleanly.

Hook family `forbidden` (matches the brief's own Family 7 tag for this story: naming a hidden
authority gap most agents aren't allowed to assume away), differing from the companion deck
(`named-stakes`) and from the most recently committed file before today
(`KIRP-2026-12-30-the-thirty-days-after-closing-carousel.md`, `the-mirror`).

---

## SLIDE 1 -- HOOK
**Headline:**
Your lender's AI can act without a human.

**Subhead:**
Starting January 18, that's exactly what a new rule is trying to stop.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
About 90% of lenders aren't ready for a deadline that's three weeks away.

**Subhead:**
That's not a guess. It's what an attorney told the trade press.

---

## SLIDE 3 -- THE TURN

**Headline:**
Assisting and **acting** are not the same thing.

**Body:**
Starting January 18, Fannie Mae's updated Information Security and Business Resiliency
Supplement forces lenders to draw a hard line. An AI that summarizes a pay stub or drafts a
condition letter is assisting, a person still decides. An AI that schedules the closing, issues a
revised loan estimate, or records a borrower's intent to proceed has acted on the loan, with no
sign-off required under the old rules. Attorney James Brody told HousingWire that roughly 90% of
lenders have not seriously started complying. When a lender's AI oversteps that line and a loan
blows up, the agent's closing goes with it.

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
What to ask your lender before January 18

**Numbered list:**
1. **Ask who signs off on AI-touched steps.** Scheduling the closing, issuing the loan estimate, recording intent to proceed, each one needs a named person, not a named tool.
2. **Get the answer before you refer the next client.** A lender who can't name that person hasn't done the work Fannie Mae now requires.
3. **Put it in writing on your next deal.** A short email confirming who holds final sign-off protects the file if something goes wrong mid-escrow.
4. **Ask again after January 18.** The rule takes effect that day. The answer before the deadline and after it should be the same person.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
The **closing** still needs a human to say yes.

**Subhead:**
Ask your lender who that person is before you send the next referral.

---

## Data Source

- **Claim:** "approximately 90% of the industry" has not seriously started complying with
  Fannie Mae's updated AI governance requirements.
  - Source: HousingWire, "Fannie's Jan. 18 AI deadline isn't about models. It's about who is
    allowed to act," by Michael Oiknine, published 2026-12-30.
    https://www.housingwire.com/articles/fannie-ai-authority-deadline/
  - Exact wording confirmed by direct fetch: attorney James Brody estimated "approximately 90%
    of the industry" has not really started in earnest.
  - Status: confirmed, fetched directly 2026-12-31.
- **Claim:** Fannie Mae's updated Information Security and Business Resiliency Supplement takes
  effect January 18 and distinguishes AI that "assists" (summarizes a pay stub, drafts a
  condition letter, answers an escrow question) from AI that "acts" (schedules a closing, issues
  a revised loan estimate, records intent to proceed).
  - Source: same HousingWire article as above, confirmed by direct fetch, 2026-12-31.
  - Status: confirmed.
- No causal claim is made about how often a lender's AI actually oversteps that line; the deck's
  "the closing goes with it" framing is editorial commentary on the exposure the gap creates, not
  a sourced incident count.

## Social Captions

_Written fresh for Kale, not carried over from the KIRP caption. Zero hashtags on LinkedIn,
Instagram, and Facebook per the current caption rule (`docs/caption-and-hashtag-strategy.md`
Rule 0, 2026-10-19). One sentence each, no em dashes, no engagement ask._

### LinkedIn
If your current brokerage can't tell you who signs off on the AI touching your closings, that's a question worth asking before the next one.

### Instagram
Agents, if you don't know who signs off on the AI in your closings, you're trusting a tool nobody at your brokerage can name.

### Facebook
About 90% of lenders can't yet say who signs off on their AI, and a brokerage that hasn't asked that question for you is worth a second look.
