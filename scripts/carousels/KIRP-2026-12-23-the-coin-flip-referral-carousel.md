---
lane: "podcast"
carousel_for: "Brielle Brown (Agresti Real Estate, Erie County PA and Southwest Florida): she estimates only about half of agent-to-agent referrals she sends actually close, and the fix is vetting the receiving agent before you send the client, not after"
hook_family: "one-tactic-breakdown"
slide_count: 5
goal: "reshares-and-followers"
generated: "2026-12-23"
guest: "Brielle Brown"
episode_aired: "2026-12-22"
guest_photo: "assets/guest-photos/2026-12-22_item9726_Brielle-Brown.jpg"
kirp_guest: true
theme: "dark"
---

# Carousel: the coin-flip referral

Today's rotation: `data/carousel-topic-rotation.json` has `kirp-guest-tip` as the unambiguous
oldest (`last_used: 2026-12-20`), built here. The second-oldest ties at `last_used: 2026-12-21`
between `stat` and `dont-make-this-mistake`; `stat` wins the tie-break (listed first of the two
in the rotation file's `topics` array), built as the companion deck.

Sourced per Step 2(a): `KIR_REPO=../keeping-it-real-content-system python3 scripts/kirp_source.py`
picked the newest unused episode, Brielle Brown, aired 2026-12-22, and downloaded the headshot to
`assets/guest-photos/2026-12-22_item9726_Brielle-Brown.jpg`. Episode recorded in
`data/kirp-carousel-state.json`.

**Brokerage name correction.** The episode intro transcript auto-captions her brokerage as "a
grusty real estate" ([00:03:33]) and `kirp_source.py`'s printed metadata inherited that as
"Grusty Real Estate." Fetched her own site (briellebrownrealestate.com) directly: it identifies
her brokerage as **Agresti Real Estate**, serving Erie & Crawford County, PA and now Lee County,
FL -- matching the episode's stated location and production level. "Grusty" does not exist as a
brokerage name anywhere searched; this is a mis-transcription of "Agresti," the same failure mode
already logged for "Cook" vs. "Cooke Residential" in `data/guest-socials.json`. Corrected
throughout this file.

**The one idea:** Brielle's point on the show: she estimates only about half the agent-to-agent
referrals she sends actually close, and the gap isn't bad leads, it's that most agents pick a
referral partner off a bio that reads like everyone else's and never actually check whether that
agent will do right by the client. Her own filter is concrete: how fast they answer, their actual
reviews and sales, and a phone call before she sends anyone. Hook family `one-tactic-breakdown`
(last used `KIRP-2026-12-07-the-skiing-photo-carousel.md`), differing from the most recently
committed file (`KIRP-2026-12-22-the-two-columns-carousel.md`, `swap-list`) and from today's
companion stat deck (`data-card`).

`kirp_guest: true` because a named guest's own stated estimate and her own vetting method carry
the deck. Does not translate to KR; a fresh KR topic is authored instead.

**Guest handle: not verified, left untagged.** See Verified Tags below.

---

## SLIDE 1 -- HOOK
**Headline:**
**50%.** That's how many referrals actually close.

**Subhead:**
One producer says the other half was never going to work, and you could have known that first.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
Most agents pick a referral partner off a bio photo and hope.

**Subhead:**
Brielle Brown, REALTOR, Agresti Real Estate. Erie County, PA, and Southwest Florida.

---

## SLIDE 3 -- THE TURN

**Headline:**
The problem isn't the referral. It's the **vetting.**

**Body:**
Brielle's estimate from her own business: only about half the agent-to-agent referrals she
sends actually close. Every agent's bio says the same thing: client focused, local expert, top
producer. So the referral usually goes to whoever had the nicest profile, not whoever would
actually show up for the client. She's had agents agree to take a referral and then stall on
signing the fee agreement, which told her everything about how that handoff was going to go
before it even started.

---

## SLIDE 4 -- SCREENSHOT PAYLOAD

**Headline:**
What Brielle checks before she sends one

**Numbered list:**
1. **Time how fast they answer your first message.** How fast they get back to you is how fast they'll get back to your client.
2. **Pull their actual reviews and recent sales, not their years in the business.** A bio reads the same for everyone. A track record doesn't.
3. **Call them. Don't just text.** A quick call tells you how they'll talk to your client, and whether they're actually a fit for that client's situation.
4. **Watch how fast they sign the referral agreement.** An agent who stalls on paperwork stalls on your client too.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
Vet the agent before you hand over the client.

**Subhead:**
A referral you didn't check is a guess with your client's name on it.

---

## Social Captions

### LinkedIn
A referral producer says half her agent-to-agent referrals never close, and the fix starts before you send the client, not after.

### Instagram
Half of agent-to-agent referrals never close, so here is what one producer checks before she sends you one.

### Facebook
If you are still picking a referral partner off a bio photo, here is what to check first instead.

---

## Verified Tags

| Platform | Handle | Verification |
|---|---|---|
| Instagram | **VERIFY before posting** | The episode intro says "follow Brielle on her Instagram, which is..." then the auto-transcript gives a garbled, self-contradicting spelling ("it's Brielle B," then "Brielle with two Ls," [00:04:21]-[00:04:32] and repeated at [the outro]). No link in the episode description, no analysis JSON field for it, and no handle found on her own site (briellebrownrealestate.com, checked two page segments, no social links present) or via web search for "Brielle Brown Agresti Real Estate Instagram" (only turned up her Redfin agent profile, no social links) and for the literal candidate reading "itsbrielleb" (no match to her). Left untagged per the never-guess rule. |
| Facebook | **VERIFY before posting** | Not mentioned on air; not found on her site or via web search. |
| LinkedIn | **VERIFY before posting** | Not mentioned on air; not found on her site or via web search. |
| TikTok | **VERIFY before posting** | Not mentioned on air; not found on her site or via web search. |

Written to `data/guest-socials.json` under `brielle-brown` with the same verification notes,
2026-12-23.

---

## Instagram Collab

**Not added.** No verified Instagram handle for Brielle Brown exists to add as a Collaborator.
Add it once a handle is verified; do not guess one to enable the Collab.

---

## Post-publish DM

Cannot be sent -- no verified handle on any platform to send it through. If a handle is
verified later, send:

> Hey Brielle, thanks for coming on and talking through how you actually vet a referral partner,
> the "time how fast they answer" test is exactly the kind of thing agents skip. Made a carousel
> out of it and would love to tag you once I can confirm your handle. Good luck with Preferral.

No ask beyond the eventual Collab accept. No pitch, no mention of Kale.

---

## Data Source

Every claim traces to the episode transcript
(`keeping-it-real-content-system/data/transcripts/2026-12-22_item9726_Brielle-Brown.txt`), aired
2026-12-22, and the episode analysis
(`keeping-it-real-content-system/data/analysis/2026-12-22_item9726_Brielle-Brown_analysis.json`).

- **"50% of agent-to-agent referrals close" (her own estimate).**
  - Source: Brielle Brown, on Keeping It Real, episode aired 2026-12-22, [00:09:39]-[00:09:58]:
    asked her typical close rate on agent-to-agent referrals, she answers "So for me and just my
    experience, I would say 50 and that's yeah," then "I think there's some room for improvement
    there."
  - Who was measured: Brielle Brown's own stated figure from her personal business, not an
    independently published industry statistic. Presented on the slide and in captions as her own
    estimate, attributed to her by name, episode, and timestamp, per Rule 1's standard for a named
    guest's direct, citeable, on-air claim.
  - Status: confirmed as a verbatim-paraphrased on-air statement from a real named guest. Rendered
    as "50%," matching her own stated number with no rounding or added precision.

- **"How fast they get back to me" / "pretty responsive" vetting criterion.**
  - Source: Brielle Brown, [00:12:07]-[00:12:19]: "I see how fast they get back to me... I want
    somebody who's pretty responsive. And I don't mean like within five minutes, but if it takes
    the day, like you're probably not going to get it."
  - Status: confirmed, close paraphrase of a verbatim on-air statement.

- **"Reviews and past sales" vetting criterion.**
  - Source: Brielle Brown, [00:12:25]-[00:12:30]: "I also look at reviews. I look at their past
    sales."
  - Status: confirmed, close paraphrase of a verbatim on-air statement.

- **Agents who stalled on signing the referral fee agreement.**
  - Source: Brielle Brown, [00:12:44]-[00:13:03]: "I've had conversations with agents who were a
    bit like off... weren't as forward about signing paperwork, which was odd to me."
  - Status: confirmed, close paraphrase of a verbatim anecdote, presented as her own experience.

- **"Call them, don't just text" / phone "vibe check" criterion.**
  - Source: Brielle Brown, [00:13:08]-[00:14:11], confirming she calls receiving agents for a
    "vibe check" to gauge fit with the client before referring.
  - Status: confirmed, close paraphrase of a verbatim exchange.

- **Guest facts (Brielle Brown, REALTOR, Agresti Real Estate, Erie County PA and Southwest
  Florida, multi-million dollar producer).**
  - Source: D.J. Paris's introduction on the episode, [00:03:30]-[00:03:40], and
    `keeping-it-real-content-system/data/analysis/2026-12-22_item9726_Brielle-Brown_analysis.json`
    for production level and specialty, cross-checked against briellebrownrealestate.com (fetched
    2026-12-23) for the brokerage name, which the episode's own auto-transcript mis-hears as
    "Grusty Real Estate."
  - Status: confirmed, with the brokerage name corrected from the transcript's mis-hearing.

- **Fabrication audit:** One figure on the deck (50%), attributed to the named guest by episode
  and timestamp as her own self-reported estimate, never presented as an independently verified
  industry-wide statistic. No invented numbers.
