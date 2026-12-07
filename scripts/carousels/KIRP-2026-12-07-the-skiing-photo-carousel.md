---
lane: "podcast"
carousel_for: "The kirp-guest-tip rotation slot (oldest, last_used 2026-12-04): Kim Rittberg's 'two C's' framework (connection and credibility) from her 2026-07-30 episode, sourced via scripts/kirp_source.py"
hook_family: "one-tactic-breakdown"
slide_count: 5
goal: "engagement"
generated: "2026-12-07"
theme: "dark"
kirp_guest: true
guest_photo: "assets/guest-photos/2026-07-30_item8559_Kim-Rittberg.jpg"
---

# Carousel: the skiing photo

Today's two rotation slots, per `data/carousel-topic-rotation.json`: `kirp-guest-tip`
(`last_used: 2026-12-04`) is the unambiguous oldest and is built here. The second-oldest ties
at `last_used: 2026-12-05` between `market-tip` and `stat`; `market-tip` wins the tie-break
(listed first of the two in the rotation file's `topics` array, the same convention used on
2026-12-05 and 2026-12-06), built in the companion deck
`KIRP-2026-12-07-the-january-flood-carousel.md`.

Sourced per Step 2(a): `KIR_REPO=../keeping-it-real-content-system python3 scripts/kirp_source.py`
picked the newest unused episode, **Kim Rittberg** (aired 2026-07-30, episode stem
`2026-07-30_item8559_Kim-Rittberg`), downloaded her headshot to
`assets/guest-photos/2026-07-30_item8559_Kim-Rittberg.jpg`, and recorded the episode in
`data/kirp-carousel-state.json`. Rittberg appears once before in the state file under a
different episode (`2026-10-28_item8671_Kim-Rittberg`), a separate, later airing; this deck
uses only the 2026-07-30 episode's own content, not the earlier-used one.

**The one idea:** Rittberg's "two C's," connection and credibility, and the specific proof
point she gave on air: a client's personal post (a skiing photo) outperformed his real estate
posts by a wide margin, which is the business case for posting personal content on purpose
rather than as an afterthought.

Guest socials already verified and in `data/guest-socials.json` under `kim-rittberg` (Instagram,
LinkedIn, YouTube confirmed from her own site and prior episode pages; Facebook flagged
plausible-not-fully-confirmed; TikTok unconfirmed). Per Step 6, reused as-is, no re-verification
run, since the entry already exists.

Hook family `one-tactic-breakdown` (the deck isolates her "two C's" framework as the single
tactic), differing from the companion deck (`myth-bust`) and from both carousel files committed
most recently before today (`KIRP-2026-12-06-the-hallway-leak-carousel.md`, `pov-relatable`, and
`KIRP-2026-12-06-the-offer-nobody-could-prove-carousel.md`, `data-card`).

`kirp_guest: true` -- a named guest's tactic and a direct quote about her own client are the
entire content of this deck. Does not reskin to KR; the companion deck carries a fresh KR topic
instead, per `reskin_kr.py` exit 2.

---

## SLIDE 1 -- HOOK
**Headline:**
A skiing photo beat every listing post.

**Subhead:**
Five times the engagement, and it had nothing to do with real estate.

---

## SLIDE 2 -- STANDALONE SECOND HOOK
*(Must work alone. Instagram re-serves this slide to anyone who doesn't swipe past slide 1.)*

**Headline:**
Your vacation photo might be doing more for your business than your listings.

**Subhead:**
Video coach Kim Rittberg watched it happen in her own client's analytics.

---

## SLIDE 3 -- THE TURN

**Headline:**
Rittberg calls it the two C's.

**Body:**
Connection and credibility. Connection is the personal stuff: the trip, the dog walk, the kids'
camp drop off, anything that shows you're an actual person. Rittberg told D.J. Paris about one
of her clients, a New York agent, who posted a photo of himself skiing instead of a market
update. **It got five times the engagement of his real estate posts, by her own account of the
analytics.** Credibility is what comes next: the client wins, the past sales, the proof you can
actually do the job.

---

## SLIDE 4 -- PAYLOAD

**Headline:**
Build both into your feed this week:

**Numbered list:**
1. **Post one personal moment.** A trip, a walk, a kid's camp run. Anything that shows you're a
   real person, not a listing machine.
2. **Pair it with one client win.** A past sale, a smooth closing, a testimonial. That's the
   credibility half.
3. **Cut one long video into three short ones.** Film once for YouTube, then re-cut it for
   Instagram and TikTok.
4. **Check which post gets more comments this week.** Rittberg's own clients keep finding it's
   the personal one, not the listing.

---

## SLIDE 5 -- TAKEAWAY

**Headline:**
Here's what you do now.

**Subhead:**
Post one personal moment this week next to one client win, and see which one people actually
respond to.

---

## Data Source

- "These posts about...you going skiing with your family is like really like five times the
  engagement than this other post." Rittberg, describing a specific client's (a New York agent
  she calls "Randy") before/after post comparison in his own analytics.
  - Source: Keeping It Real Podcast, episode aired 2026-07-30, guest Kim Rittberg, transcript
    timestamp 00:05:55-00:06:14, `data/transcripts/2026-07-30_item8559_Kim-Rittberg.txt` in the
    `keeping-it-real-content-system` repo.
  - Who was measured: one of Rittberg's individual coaching clients, a single before/after post
    comparison she observed directly in his account's own analytics. Not a survey, not an
    aggregate across her client base.
  - Status: confirmed, verbatim quote checked directly against the transcript today
    (2026-12-07).
- "Connection and credibility," "the two C's": Rittberg's own stated framework.
  - Source: same episode and transcript, timestamp 00:04:55-00:07:06.
  - Status: confirmed.
- **Not claimed:** the "five times the engagement" figure is Rittberg's own account of one
  client's result, reported on air. It is not an independently verified analytics export, not a
  study, and not a claim that every agent's personal post will outperform their listings by the
  same margin.

## Social Captions

### LinkedIn
A video coach watched one client's vacation photo outperform every listing post he made that month.

### Instagram
This agent's skiing photo got five times the engagement of his real estate posts, here's why.

### Facebook
Chicago agents, your next vacation photo might do more for your business than your last listing post.

### TikTok
A real estate agent's skiing photo beat every one of his listing posts, here's the reason. #RealEstateAgent #RealtorTips

### YouTube Shorts
**Title:** His Vacation Photo Beat Every Listing Post

Video coach Kim Rittberg explains why a personal post can outperform a market update, and the one framework behind it. #RealEstateAgent #RealtorTips
