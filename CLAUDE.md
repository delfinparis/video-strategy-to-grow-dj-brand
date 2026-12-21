# Claude Instructions — video-strategy-to-grow-dj-brand

Project-specific operating rules for Claude when working in this repo. Universal editorial rules live in [`docs/editorial-standards.md`](docs/editorial-standards.md); series rules live in `docs/series/`. This file captures workflow defaults that aren't editorial — things Claude should *do every time* without being reminded.

---

## Read this first: the 2026-07-21 goal reset and gate layer

The strategy changed on 2026-07-21. Before any content strategy work, read
[`docs/strategy/2026-07-21-goal-reset-and-gate-layer.md`](docs/strategy/2026-07-21-goal-reset-and-gate-layer.md)
and [`docs/content-pillars.md`](docs/content-pillars.md). The short version:

**The one thing:** *D.J. Paris tells real estate agents exactly what to do and say to grow their business.*

**Why it changed:** the Apr-Jul 2026 pivot produced a reliable content machine and **zero** recruiting
conversations, because no post in 90 days asked a viewer to raise a hand
([the review](docs/analytics/2026-07-19-pivot-results.md)).

**The week: 28 posts.** 14 videos + 14 carousels, 4 gated. The video mix is D.J.'s, 2026-09-09:
**3-4 realtor tips** (the Stupid Things lane; a Take or a guest Agent Tip counts toward it),
**2-4 News**, **3 Broker Problems** (Tue/Thu/Fri), **2-3 KIRP promos**, plus 1-2 Value Giveaways
*gated* (cut from 3 on 2026-09-09). Spotlight is a substitute. **12 of the 14 come off the
[Content Board](docs/automation/content-board.md)**; the calendar names the category and the
board names the row. Gated giveaways were cut 6 → 3 on 2026-08-19 to make room for the lanes
that had no slot; the grid and the tradeoff are in
[`schedule/master-calendar.md`](schedule/master-calendar.md). Before suggesting anything to
film, run `python3 scripts/content_board.py week --board board.json` — it is the only place
that knows which lane minimums are still unmet and whether the heat-4 slot is spent.

**Which content gets a gate — this decides how you write the close:**

| Content | Gate? |
|---|---|
| Value Giveaways (say-this / tool use-case / prompt), tool launches, event promos | **Gated** on IG + FB |
| Gated carousels (2 of 5) | **Gated** on IG + FB; LinkedIn gets a link in the first comment instead |
| News, Broker Problems, **Takes**, KIRP promos, Spotlight, the 3 open carousels | **Never gated**, any platform |
| Anything on **LinkedIn** | **Never a keyword gate.** Ever |

A gated close is a *value-exchange gate* (a keyword delivering a real artifact), permitted by the
Rule 4 exception in [`docs/editorial-standards.md`](docs/editorial-standards.md). Hollow bait
("comment YES," "save this," "follow for more") stays banned everywhere, gated or not. Ungated
content keeps the full "here's what you do now" close with zero engagement asks.

**Keywords are never invented on the fly.** Pull from [`data/keyword-registry.md`](data/keyword-registry.md)
and pass them verbatim — a reworded keyword silently breaks the ManyChat trigger and the leads vanish
with no error. Flow spec: [`docs/automation/manychat-flows.md`](docs/automation/manychat-flows.md).

**Quality floor:** the 3-pass rigor below is non-negotiable at 17 posts/week. If a week cannot clear
that bar, ship fewer posts. Volume is never the goal.

---

## When D.J. says "walk and talk", build today's script on demand

D.J.'s daily options are researched + committed by the 6am home-Mac job and
pushed to his phone (no email anymore). When he says **"walk and talk"** (with or
without a number), follow [`docs/automation/walk-and-talk-on-demand.md`](docs/automation/walk-and-talk-on-demand.md):
`git pull`, read today's `data/news-briefs/<today>.md`, show the numbered options,
let him pick, then build the chosen option through draft → stress-test → EP-polish
→ council review and deliver only the final v3 (with the `## AI Music Prompt` block
and the `## Council Review` block). If today's brief is missing, offer to run
`python3 scripts/news_brief.py` right then.

**Every walk-and-talk is 30 seconds MAX.** D.J., 2026-09-28: *"the walk and talks should be 30
seconds max."* That is **60-70 spoken words, 72 at the absolute wall**, and nothing under 58.
**One exception: Stupid Things tips run about 40 seconds** (85-100 words), D.J.'s call on
2026-09-29. See the Stupid Things section below.
This replaced the 30-35s band set on 2026-08-25, which in practice let scripts drift to 35.
Count the words in the finished script and put the count in the frontmatter; do not estimate,
because a draft that feels like 30 seconds is reliably 45. There is no earned-length exception.
Why 30: completion still gates distribution, every platform now also weights **total watch time
per viewer**, and 30 seconds is the only runtime inside all four platform bands at once
(Facebook tops out at 30, TikTok's completion band runs to 34, Shorts and Reels start rewarding
at 30). Full rationale in Rule 7 of [`docs/editorial-standards.md`](docs/editorial-standards.md).
If the material will not fit, it is two scripts, not one long one.

**Every walk-and-talk runs the same four-beat clock.** This is the structure, not a suggestion:

| Beat | Clock | Seconds | Words |
| --- | --- | --- | --- |
| **HOOK** -- the scroll-stop, one spoken line | 0:00-0:01.5 | 1.5 | 5-8 |
| **TENSION** -- what it costs, why it matters now | 0:01.5-0:06.5 | 5 | 9-12 |
| **THE POINT** -- the one idea, the whole payload | 0:06.5-0:21.5 | 15 | 28-34 |
| **PAYOFF / TURN** -- what you do now, then loop-back | 0:21.5-0:30 | 8.5 | 14-18 |
| **Total** | | **30s max** | **60-70 (72 wall)** |

**One idea, no throat-clearing.** The hook lands inside 1.5 seconds or it is not a hook. THE
POINT gets 15 seconds and half the word budget because it is the only beat the viewer came for.
There is no headroom past 30 seconds.

**Heat 4 is the default register, and heat 5 is banned.** Also 2026-08-15. The old
"one heat-4/5 post per week" ration is gone. At 30 seconds the hook carries the entire
distribution load, so a defensible reframe is no longer a strong enough reason to stop scrolling.
Write the hook on a cost, a loss, or a wrong default that someone profits from. Two guardrails
replace the ration and both are absolute: **friction points outward** at a belief, practice, tool,
system, or incentive and never at the agent (Rule 9.4), and **heat 5 — naming a person,
brokerage, coach, or product as wrong — never ships on any series.** Institutional public record
(a filed suit, a published settlement, an announced policy) stays reportable at heat 4.

**Direct, on the nose, blunt (D.J., 2026-09-11).** *"More direct, less clever, more on the nose and
simple. We often use words and phrases that would confuse the general public."* And: *"more blunt
and edgy."* Write every walk-and-talk for a viewer with no license: plain words, no wordplay, no
metaphor carrying the payload, no reframe to decode, no hedges, industry shorthand translated in
the same breath. The blog-era aside and setup-subversion asks are retired for video. Edge lives in
the words (flat verdicts, costs named as costs, at most one "hell/damn/crap," never in the hook or
a caption), never in the target: heat rules unchanged, heat 5 still banned. The rule and the
translate table are in Rule 5 of [`docs/editorial-standards.md`](docs/editorial-standards.md).

**Simpler still (D.J., 2026-09-28):** *"we're getting a little too clever with the script phrasing...
more blunt... dumbing it down a tad."* Grade 5 or lower, no sentence over 12 words, the short
common word every time, and no small metaphors ("reading the silence," "the photos are the
first showing"). Say what happens. Examples and the repeat test are in Rule 5, "the
reading-level floor."

**The four passes are non-negotiable. Run them silently, deliver only the final v3.** Even when
the first draft looks strong, never skip straight to delivery. Each pass has a concrete job:

- **Pass 1 — Draft.** Build to the 3-act spine, a deliberate hook family, a pattern interrupt, the `## AI Music Prompt` block, and all five captions. The HOOK opens with a standalone **scroll-stop** first spoken line (rule below). Draft to the four-beat clock and a 65-word budget, not to "short" — write the beat budget at the top of the draft and hold to it, because cutting a 130-word script down to 75 loses the hook's sharpness every time.
- **Pass 2 — Stress-test.** Run the **Story Pass** ([`docs/series/viral-3-act-spine.md`](docs/series/viral-3-act-spine.md)) first: does Act 2 have a real turn, not a briefing? Then the **scroll-stop test**: read only the first spoken line — does it stop the scroll on its own in 3 seconds, or is it warm-up? Then the hook 3-second test, the AI-tells scrub ([`docs/ai-tells-field-guide.md`](docs/ai-tells-field-guide.md)), and for NF confirm every claim has a named source + date + URL. Fix what fails before polishing.
- **Pass 3 — EP-polish.** Count the spoken words and land in the 60-70 band, 72 max (Rule 7), and check each beat against the clock -- an overlong TENSION beat is the most common failure. Cut whole sentences, never three words off each of five sentences, and take nothing out of the hook. Sharpen the shareable moment to one sendable line, read the close aloud and kill any motivational-poster ending, then run the one-sentence caption scrub below. Then hand v3 to Pass 4.
- **Pass 4 — Council review.** Run the finished v3 through the Short-Form Council ([`docs/short-form-council-pass.md`](docs/short-form-council-pass.md)): ten creator/marketer doctrines plus two research witnesses (Heath on curiosity mechanics, Berger on shareability) pressure-test the hook, retention, and shareability. Append a `## Council Review` block beneath v3 with 2-3 tested **spoken** scroll-stop variants mapped to hook families, a one-line why-it-works (hook mechanism / share driver / retention move), and the single dissent to A/B test next. It never adds manual on-screen text (captions build from audio) and never undoes a Pass-3 scrub. If the local deep-reference skill is installed (`~/.claude/skills/short-form-council`), load its book-backed `references/*.md` for depth; otherwise run from the doctrines in the doc. Then deliver v3 (Teleprompter block + script + AI Music Prompt + Council Review; see the teleprompter rule below).

**The 0:00 scroll-stop is mandatory, and it is spoken.** The first line out of D.J.'s mouth (0:00-0:03) has to stop the scroll on its own, before any context. captions.ai builds the on-screen captions from the audio, so the scroll-stop lives in the **spoken** first line, never a manual text overlay (that is why `scripts/strip_onscreen_text_v2.py` exists). Every walk-and-talk `### HOOK` beat opens with it:

- **Front-load the tension in the first 3-5 words.** "NAR just changed what you owe your seller" stops the scroll. "Today I want to talk about some new NAR guidance" does not.
- **One complete, arresting line that opens a loop** the video then closes. No warm-up, no "hey guys," no throat-clearing sentence before it.
- **50-60% of all drop-off happens in the first 3 seconds** (2026 retention math, [`docs/hook-matrix-cheatsheet.md`](docs/hook-matrix-cheatsheet.md)). The scroll-stop is the whole distribution lever, not a nicety.
- **The hook occupies 0:00-0:01.5 and is one sentence.** It is 5-8 words. Land it and move -- TENSION starts at 0:01.5, not at 0:03.
- **Lead on the negative.** Open on what it costs, what it is taking, or what the viewer already got wrong. Loss framing lands harder and faster than gain framing at equal magnitude, and 3 seconds is not enough time for an upside promise to register. "This is costing you a listing a quarter" beats "here is how to win one more listing a quarter." Same script, different opening valence.
- **Pull a ready first line from [`docs/opener-swipe-file.md`](docs/opener-swipe-file.md)** mapped to the chosen `hook_family`, then sharpen it to the specific news. Never write the hook cold.

Before delivering the v3, run every social caption through the scrub in the **Social
descriptions** section below: **one sentence on every platform, 1-2 hashtags on TikTok and YouTube Shorts only** (Rule 0 of
[`docs/caption-and-hashtag-strategy.md`](docs/caption-and-hashtag-strategy.md)), no em dashes,
no AI-speak. This runs every time, without D.J. asking. Do not copy caption length or hashtags
from older example scripts.

Every walk-and-talk follows the **Viral 3-Act Spine** ([`docs/series/viral-3-act-spine.md`](docs/series/viral-3-act-spine.md)): HOOK (stop the scroll + promise the payoff) → STORY (the middle is a story with a turn, not a briefing) → PAYOFF (resolve the loop → "here's what you do now" action → loop-back). The stress-test pass runs the **Story Pass** before anything else. **At 30 seconds every series runs the compressed Act 2** -- TENSION and THE POINT, with the turn living in the seam between them, then the payload. The old narrative/tactical split (full three acts for Inside the Industry and Podcast Promo, compressed for Playbook, What Actually Works and tapthis) is retired: the compressed version is now universal, because 70 words cannot hold a developed middle. The turn still has to be there. A one-sentence Act 2 with no turn is a briefing, and the Story Pass still fails it.

For the hook itself, reach into the **Hook Matrix** (Rule 10 in [`docs/editorial-standards.md`](docs/editorial-standards.md)): pick one of the nine families on purpose, log it as `hook_family` in frontmatter, and don't repeat a family across two consecutive posts. Friction families (Sacred Cow, System Indictment, Forbidden) ride heat 4 and are now the **default**, not a weekly ration (Rule 9.2, revised 2026-08-15); they point friction outward at a belief or system and stand with the agent, never at the agent. The non-friction families stay in rotation for variety, but each still has to open on a cost or a wrong default to earn heat 4. Heat 5 is banned outright. Swap/List hooks (Family 9: "don't say X, say Y," stop-doing, do-don't-in-the-room) are the default saveable format for tactical series. Roughly every couple of weeks, run one **emotional / identity** script (Rule 10.7) instead of a tip -- a permission slip or why-this-work-matters piece -- because that's what earns follows and the long comments tactics don't. Ready first lines mapped to the nine families live in [`docs/opener-swipe-file.md`](docs/opener-swipe-file.md) -- pull from there before writing a hook cold.

Before writing Act 2, decide the **story shape** ([`docs/storytelling-formats.md`](docs/storytelling-formats.md)): whose story is this and what arc does it run? Ten first-person formats, each rated Adopt / Adapt / Reject for D.J. and rewritten to survive Rules 1, 4, and 5. Format 2 (lead with proof, then teach) is the tactical workhorse; Format 10 (tell someone else's story, sourced from the KIR archive or the Kale mentor protocol) is the highest-value one and the most under-used. Formats 4 and 5 are rejected -- do not build them. Log the choice as `story_format` in frontmatter when a script deliberately runs one. Two traps that doc exists to stop: **the mad-lib blanks invite fabrication** (a "lowest moment" picked off a menu is a Rule 1 failure), and **every CTA in the source material is a Rule 4 engagement ask** -- rebuild closes on Rule 10.4/10.5 instead.

Pair every hook with a **visual open** (pattern interrupt) from [`docs/pattern-interrupt-cheatsheet.md`](docs/pattern-interrupt-cheatsheet.md). D.J. films walk-and-talks on a selfie stick, so the visual open is one of seven one-handed, mid-walk moves (The Stop, Push-In, Whip, Walk-Toward, One Prop, Location Cold-Open, Gesture-On-Beat). Pick one on purpose, log it as `pattern_interrupt` in frontmatter next to `hook_family`, and don't repeat the same move two posts in a row. The spoken hook still does the heavy lifting (captions.ai builds captions from audio); the visual open is the second stop signal. When the script is on-site at a property, prefer the Location Cold-Open -- the property is B-roll you can't otherwise shoot.

## The Notion Content Board is where finished scripts wait

Every lane's picked-over inventory lives on the [Content Board](https://www.notion.so/35037694472d47d9a5c8c34cfa95d9e4)
in Notion, and **every row carries its finished v3 in the page body** -- D.J. opens
a row and films it. A row with a good hook and an empty body is a failure, not a
draft. The contract, the lane targets, and the body template are in
[`docs/automation/content-board.md`](docs/automation/content-board.md); the
deterministic half is `scripts/content_board.py` (exit 10 = work due, same
convention as `stupid_things.py`). The board carries no Source and no Bank ref
column on purpose -- the receipt lives under `## Data Source` in the body and the
bank pointer lives in the footer line.

## When the script is posted, work the first hour (engagement ops)

These are not editorial -- they're posting-day habits the algorithm rewards harder than anything in the script (Rule 10.4-10.6):

- **Reply to every comment in the first 60 minutes.** Creator replies are weighted for distribution and turn one comment into a thread.
- **Pin a value-extending first comment** -- the exact script, the next step, the receipt/source -- never a "follow me." Drives comment-section dwell without an ask.

---

## No production notes between spoken lines, and every script gets a Teleprompter block

**D.J., 2026-10-13:** production notes between the spoken copy get in the way when he pastes
the script into a teleprompter. Two rules, every video script, every series:

1. **Under each `### BEAT` heading goes only what D.J. says out loud.** No `*Production: ...*`
   lines, stage directions, B-roll or text-overlay cues, `(beat)` / `[pause]` asides, or italic
   notes between or inside beats. Filming and delivery notes go in a `## Production Notes`
   section *after* the script. The pre-script `**Filming:**` line stays where it is.
2. **Run `python3 scripts/teleprompter.py <script.md>` on every finished script**, after the
   last edit to the spoken words and before commit. It writes a `## Teleprompter` section right
   above `## Script`: the spoken lines only, one paragraph per beat, built from the beats so it
   can never drift from them. Re-run it after any later edit; it replaces the old block. The
   email pipeline does the same thing in code (`addTeleprompter()` in the Apps Script), and
   inline deliveries in chat carry the same block. Never retype it by hand.

The beat headings themselves stay in `## Script`: the word-count checks, the Content Board
parser and the Apps Script section check all read them. Everything else in the package (AI
Music Prompt, Data Source, social captions, Council Review) is unchanged.

---

## Always include an AI Music Prompt with every walk-and-talk script

**Scope:** Every walk-and-talk talking-head script in this repo (30s max; Stupid Things about 40s). Specifically:
- All `scripts/stupid-things/` scripts
- All `scripts/broker-problems/` scripts
- All `scripts/inside-the-industry/` scripts (NF, IS, IA)
- All `scripts/the-playbook/` scripts
- All `scripts/takes/` scripts
- All `scripts/ai-tip-of-the-week/` scripts
- All `scripts/podcast-promos/` scripts
- Any new short-form talking-head series we add

D.J. calls these "walk-and-talks." They get cut in CapCut and need a music bed at 10-15% volume per [`docs/capcut-editing-playbook.md`](docs/capcut-editing-playbook.md) Part 6.

**The rule:** Every walk-and-talk script must end with an `## AI Music Prompt` section *beneath* the `## Data Source` section. D.J. edits only in CapCut, so there is a single CapCut prompt — no Suno/Udio. Format:

```markdown
## AI Music Prompt

**Vibe:** [one-line description tuned to this specific script's energy]

**CapCut AI Music:**
> [calibrated CapCut prompt, <=300 chars — start from the matching preset in docs/ai-music-prompts.md, then tune BPM/energy/key descriptors to the actual script content]
```

**Where to pull the templates from:** [`docs/ai-music-prompts.md`](docs/ai-music-prompts.md) has CapCut presets for each lane (NF default, NF big-number, IS, IA, Playbook/tactical, Take, AI Tip of the Week, podcast promo, Stupid Things, Broker Problems, Chicago Agent Spotlight) plus the master template, the instrument-register table, and the troubleshooting table.

**Don't just paste the preset verbatim.** Tune it:
- **BPM:** 90 for sober/legal news, 95 default NF, 100 for big-number / scoreboard moments, 105-108 for tactical/upbeat, 90 for reflective synthesis.
- **Energy descriptor:** Match the script's emotional register. A $52M settlement is "urgent but controlled." A "five brokerages in three months" scoreboard is "confident with forward momentum." A reflective IS about top producers is "warm and authoritative."
- **Key feel:** Default minor-key-but-hopeful. Major-leaning for Playbook/AI Tip/Podcast Promo. Avoid pure-dark minor unless the news genuinely warrants it (it almost never does).

**Non-negotiables in every prompt** (v2, 2026-11-03; these are what make tracks voiceover-safe):
- `Instrumental only.` as the **first words**
- BPM as a number and the script's real runtime (`30s`; Stupid Things `40s`)
- Instruments chosen by register: a low pad or sub bass plus one high, airy element. Piano, electric piano, guitar and plucked synth sit in the band speech needs and are never the lead sound
- `Sparse midrange, leaves room for a speaking voice.`
- The arc, not a loop: `Full energy from the first beat, subtle lift at {7s or 15s}, clean ending.`
- **Describe, don't exclude.** No `no X` phrases by default and never `loopable`. At most one exclusion, added only to fix a problem heard in a generated track (e.g. `No vocals.` at the end after a vocal leak)

Why: the 2026-11-03 audit found ~3 "no X" phrases per prompt and piano/guitar leads blurring D.J.'s voice; the side-by-side test is in [`docs/audits/2026-11-03-capcut-music-v2-test.md`](docs/audits/2026-11-03-capcut-music-v2-test.md).

**When in doubt:** Use the NF default preset from [`docs/ai-music-prompts.md`](docs/ai-music-prompts.md) and tune from there.

---

## When updating older scripts

If you're editing a script that doesn't have an `## AI Music Prompt` section yet, add one. Don't ask first — it's a known gap from before this rule existed.

---

## What walk-and-talk does NOT include

These series don't need an AI Music Prompt block (different format or already-set audio):
- `scripts/agent-tip-of-the-day/` — frozen / curation-pending, don't touch
- `scripts/ai-agent-minute/` — frozen, don't touch
- `scripts/reels/` — these are generated assets, not scripts
- `data/news-briefs/` — these feed scripts, they're not scripts themselves

---

## Social descriptions: one sentence, almost no hashtags, no em dashes, no AI speak

**Scope:** Every social caption block in every script in this repo (LinkedIn, Instagram Reels, TikTok, YouTube Shorts, Facebook). Applies in addition to the universal Rule 5 in `docs/editorial-standards.md`.

**No X/Twitter captions.** D.J. does not use X. Scripts produce five captions (LinkedIn, Instagram Reels, TikTok, YouTube Shorts, Facebook). Do not add an `### X (Twitter)` block to any script, and remove one if you find it in an older script you're editing.

**The rule:** Social captions get the strictest scrub.

- **Zero em dashes.** Not `—`. Not `--` (the editorial-standards substitute). Use periods, commas, or restructure the sentence. The `--` substitute is fine in spoken-script sections, length justifications, and Data Source notes; it is banned in social captions because it reads as AI-generated copy on a social feed.
- **Zero AI-speak transitions.** No "Here is what this means," "Here is the part that makes this interesting," "Here is why that matters," "Worth noting," "That should change everything," "In a market like this," or any of the banned AI-speak words from Rule 5.
- **Zero throat-clearing setups.** A new paragraph in a social caption should not begin with a transition sentence whose only purpose is to set up the next sentence. Cut the transition; lead with the substance.
- **One sentence per caption, every platform (D.J.'s call, 2026-10-19).** Under about 150 characters, written the way D.J. would type it on a phone: a reaction or a point of view, not a summary of the video. The plain search phrase an agent would type lives inside that sentence. No second paragraph, no stats or source names (the video and the Data Source section carry those). Long captions read as ghostwritten and cost the post its authenticity. Same rule on LinkedIn, Instagram, TikTok, YouTube Shorts, and Facebook so the brand reads the same everywhere. YouTube Shorts still gets its `**Title:**` line; the description is the one sentence. On gated IG/FB posts the one sentence is the gate. Full rule: Rule 0 of [`docs/caption-and-hashtag-strategy.md`](docs/caption-and-hashtag-strategy.md).
- **Hashtags: 1-2 on TikTok and YouTube Shorts, zero on LinkedIn, Instagram, and Facebook.** Tags stay only where the platform still uses them to sort and surface a post. TikTok and YouTube Shorts get one or two plain topical keyword tags (`#RealEstateAgent`, `#ChicagoRealEstate`). No brand tag, no `#shorts`, no `#fyp`. The 3-5 / 2-3 caps are retired. **The tags sit at the end of the caption sentence with no `Hashtags:` label**, because D.J. copies caption and tags in one paste and the label word comes with it.
- **Never copy caption length or hashtags from an older example script.** Every script written before 2026-10-19 carries multi-paragraph captions and a hashtag block. Series standards that still describe longer platform-shaped captions are overridden by this rule.
- **Apply this automatically every time.** Do not wait for the user to ask for the scrub. Any script draft, polish pass, or rewrite that includes social descriptions must run them through this filter before commit.

If a sentence in a social caption needs a pause that an em dash would normally create, restructure as two short sentences. "X. Y." beats "X -- Y." in every social-feed context.

---

## CapCut AI Music prompts: 300-character hard cap

**Scope:** Every CapCut AI Music prompt this repo produces, whether it lives in the `## AI Music Prompt` section of a script or is sent inline in a chat reply.

**The cap:** 300 characters maximum, including spaces and punctuation. CapCut's AI music input has a hard 300-char limit; longer prompts get truncated silently and the generator works from a partial input.

**What a CapCut prompt must include in 300 chars:**

1. `Instrumental only.` (always first)
2. Style / genre + mood, 2-4 words (e.g., "modern news-explainer underscore, urgent but controlled")
3. BPM as a number and runtime (e.g., "95 BPM, 30s")
4. 3-4 instruments chosen by register (e.g., "pulsing low synth pad, deep sub bass, tight kick, soft ticking hi-hat")
5. `Sparse midrange, leaves room for a speaking voice.`
6. The arc (e.g., "Full energy from the first beat, subtle lift at 7s, clean ending.")

The CapCut prompt is the only music prompt (no Suno/Udio). If it won't fit, shorten the style words before touching items 1, 5 or 6, rather than ship an over-cap prompt that gets truncated. If a prompt would be meaningfully better at 350-400 chars, flag it and ask whether to split into two CapCut generations.

---

## AI tells: scrub against the field guide before commit

**Scope:** Every script section and every social caption block this repo produces. Reference: [`docs/ai-tells-field-guide.md`](docs/ai-tells-field-guide.md).

**The rule:** Read the field guide mentally before drafting. The vocabulary bans (banned adjectives, verbs, metaphorical nouns, hedging markers, transition phrases, promotional buzzwords, conclusion clichés) apply automatically. The "Used Once" patterns (negative parallelisms, Rule of Three, contrast structure, data-as-character personification, aphoristic closes, triple-word repetition, "Here's the [adjective] part" reveals) must be deployed deliberately and never stacked within the same script.

**Apply at draft time, not as follow-up scrub.** If you catch yourself reaching for "delve," "tapestry," "It's not X, it's Y," or any of the patterns on the field guide list -- pick a different construction before writing it.

**Pre-commit self-audit** (per the field guide's Part 8 checklist):

- Scan every social caption for em dashes (`-` or `--`). Restructure if present.
- Count "It's not X, it's Y" / "Not just X, but Y" constructions. Max one per script.
- Count Rule-of-Three constructions (triple lists + triple adjectives + triple-word staccato). Max one per script.
- Scan against the vocabulary lists in Parts 1 of the field guide.
- Read the close aloud. If it sounds like a motivational poster, rewrite.
- Check the action layer count -- if every recent script opens with "Three plays," vary it.
- Scan for self-answered rhetorical questions.
- Verify hedging language is intentional, not reflexive.

**If a pattern works hard and earns its place, keep it.** The discipline is about not stacking, not about banishing every rhetorical move. One sharp "It's not X, it's Y" lands; three in the same script reads as AI.

**When the field guide and a script's specific editorial framing conflict:** the field guide wins unless there's a specific reason to override, documented in the script's Production Notes.

---

## Building a podcast promo? Use the Hype Machine engine

Any walk-and-talk that promotes a podcast episode (Keeping It Real or Coffee Talk with Tim & D.J.) goes through the engine, not freehand. It turns one episode into a "on this episode we got into X, Y, Z, we solved these problems for agents, here's a tip for your next client" promo.

1. **Build the brief:** `python scripts/podcast-promos/build_promo_brief.py <kir|coffeetalk> <episode-query>` (query matches a guest name or slug fragment). It pulls the episode's own intelligence into the five-beat arc and writes a brief to `scripts/podcast-promos/_briefs/`.
2. **Read the format spec:** [`docs/series/podcast-promo-hype-machine.md`](docs/series/podcast-promo-hype-machine.md) -- the arc, the source adapters, and the full-package output spec.
3. **Check + update the registry:** [`scripts/podcast-promos/promo-registry.md`](scripts/podcast-promos/promo-registry.md). Across 700+ KIR episodes the same tip repeats; verify the hook and tip haven't aired, then add a row.
4. **Output the full package** to `scripts/podcast-promos/<show>-<slug>.md`: spoken script + B-roll + AI music prompt (Podcast promo preset) + all five social descriptions. Reference: [`scripts/podcast-promos/kir-2026-01-30-amanda-pendleton.md`](scripts/podcast-promos/kir-2026-01-30-amanda-pendleton.md).

The tip is the payload: lift one physical, do-it-tomorrow tactic from the episode. No fabricated stats -- every number traces to the analysis JSON (KIR) or the aired script (Coffee Talk).

---

## D.J. says "takes"? Show the week's options, then build the pick

When D.J. says **"takes"** (with or without a number), work from the weekly brief:

1. `git pull` (3 devices), then read the newest `data/take-briefs/*.md`.
2. Show the options as a short numbered list: the cow plus its one-line hook. No preamble.
3. D.J. picks a number, or several. Build each per the standard below.
4. If today's brief is missing, run `python3 scripts/take_brief.py` right then. It needs no API
   key and no network. If the brief exists but its options still say `_[routine fills in]_`, the
   Sunday routine died halfway: source the receipts and write the hooks live before building.

The brief is produced Sunday 7:00am CT by the **Take Brief** routine, which runs the script and
then web-verifies every option marked NEEDS RECEIPT. Full chain, and why it deliberately does
NOT use the walk-and-talk email machinery: [`docs/automation/take-brief.md`](docs/automation/take-brief.md).

## Building a take? Follow the take standard

Build per [`docs/series/take-standard.md`](docs/series/take-standard.md). **Since 2026-09-09 a
take has no slot of its own**: it counts as one of the week's 3-4 realtor tips (at most one a
week), ungated on every platform, output to `scripts/takes/TAKE-###-slug.md`.
The short version:

1. **Re-verify the receipt before drafting, every time**, whatever the brief says. A brief is a
   shortlist, not a clearance. Entries marked `evidence: research` in
   [`data/sacred-cows.md`](data/sacred-cows.md) have no sourced number yet; if one cannot be
   found, drop the option rather than soften the claim. No repeats inside 8 weeks.
2. **Five beats in 75 words.** THE COW → WHO PROFITS → THE RECEIPT → THE SWAP → LOOP-BACK. Beat 2
   (who makes money from this belief surviving) is what makes it a take instead of a tip. Beat 4
   is the "do Y instead" half and it is not optional -- an indictment with no swap is a rant.
   Under the 30-35s rule each beat is **one sentence** (THE RECEIPT can take two), and beats 1 and 2 often share one:
   "You are still paying for [cow], and [who] is the reason it never dies."
3. **Heat: 4 every day the lane runs.** Mon, Wed and Fri all sit at 4. The old "3.5 Mon/Fri,
   one 4 on Wed" split is retired along with the Rule 9.2 weekly ration (2026-08-15) -- there is
   no friction slot to spend anymore. Heat 5 (naming a person, brokerage, coach, or product)
   is banned outright in this lane, as everywhere.
4. **Rotate the hook family** so three swaps a week don't read formulaic: Mon Family 9, Wed
   Family 2 or 4, Fri Family 5, 7, or 8. Never the same family as the day's paired carousel.
5. **Pair it.** Each take shares its bank entry with that day's take carousel and logs one row in
   the rotation table for both. Video argues it, carousel hands over the receipt.
6. **Never gate a take.** No keyword, on any platform, including IG and FB.

Two extra checks in the stress-test pass: the **rant test** (strip the swap -- is what's left
still worth posting?) and the **recruiting test** (read the hook as a good agent who might join
Kale; do they respect D.J. more or less?).

## D.J. says "stupid things" or "realtor tips"? Pull from the bank, then build the pick

The **Stupid Things Realtors Do** lane is the realtor-tip lane: a specific mistake agents make
and the exact thing to do instead. **Since 2026-09-09 it is 3-4 a week and it leads the daily
walk-and-talk brief** (2-3 `[TIP]` options above at most 2 news options). Standard:
[`docs/series/stupid-things-standard.md`](docs/series/stupid-things-standard.md). Charter and
qualifying test: [`data/stupid-things.md`](data/stupid-things.md). The Take is now a *source*
for this lane, not a slot: a take is a tip with a who-profits beat.

1. `git pull` (3 devices), then `python3 scripts/stupid_things.py pick --count 5 --stdout`.
2. Show the options as a short numbered list. No preamble.
3. D.J. picks a number. Build it through the four passes, out to
   `scripts/stupid-things/STUPID-###-slug.md`.
4. **Re-verify the receipt at build time, every time.** Most bank entries ship
   `receipt: needed` on purpose. If a number cannot be sourced to a named publisher and a year,
   drop it or run the script without a number. Never soften an unverified figure into a claim.
5. **Log the angle when the script is done**, or it stays in the pool and gets built twice:
   `python3 scripts/stupid_things.py log --id ST-00XX --script scripts/stupid-things/...md`
   A script that lives only on the Content Board logs as `--script "board: <notion url>"`.
6. **`python3 scripts/stupid_things.py board-check`** reads the bank against the board cache and
   the repo scripts and exits 12 if they disagree: an angle already built but still offered, a
   receipt the bank calls confirmed that a build disproved, or an angle logged against a script
   that is not there. It runs in the Sunday backstop; run it by hand after any out-of-band build.
   See [`docs/automation/stupid-things-bank.md`](docs/automation/stupid-things-bank.md).
7. **`python3 scripts/stupid_things.py receipt-check`** runs the intake receipt gate over the
   whole bank and exits 13 if a banked `confirmed` receipt would be refused today: a vendor or
   aggregator source, or a `year` that disagrees with the source's real publication date. On
   2026-09-10 an audit of all 39 confirmed receipts found 19 false and 11 partly wrong
   ([the audit](docs/audits/2026-09-10-stupid-things-receipt-audit.md)). **The bank is a
   shortlist, not a clearance. Re-verify at build time on every path, every time.**

**Availability is counted in angles, not practices** (D.J., 2026-08-13). The same practice runs
again as long as the angle on the *solution* is new; a reword is not a new angle and
`intake` refuses it. Bank target 20, refill fires at 5, and the weekly routine only does the
expensive scouring when `health` returns exit code 10. Full chain:
[`docs/automation/stupid-things-bank.md`](docs/automation/stupid-things-bank.md).

**Every tip follows D.J.'s own script (2026-09-29, STUPID-030).** He wrote it himself and said
*"let's use it as a guidepost for these scripts."* Five beats: HOOK *"Hey Realtors, [the thing]
is really stupid."* > WHY (cause and effect: "If you X, you've trained them to Y") > THE SOLUTION
(opens *"Here's the solution"*) > SAY THIS (the exact words or steps, first person, real numbers)
> CLOSE (one plain line restating the principle). **About 40 seconds: 85-100 words, 105 wall,
grade 7 or lower, no sentence over 24 words.** This lane is the one exception to the 30-second
cap. "Stupid" is said once, in the first line, aimed at the behavior; "dumb" and softer words are
banned; the fixed words are a protected signature (Rule 6). The old separate line "That's really
stupid. Here's why." and the STUPID-004 model are retired. Look for the contrarian angle first
(something agents think they do right). The model and the full clock:
[`docs/series/stupid-things-standard.md`](docs/series/stupid-things-standard.md).

Two things this lane does that the others do not: every entry is tagged `target: sideways`
(the agent on the other side of the deal) or `target: self` (the viewer), and `pick` alternates
them so the lane never becomes all-confessional or all-finger-pointing. Sideways is the default
because the good agent watching is the wronged party, not the accused. Say **"stupid things
refill"** to run a refill by hand.

## D.J. says "broker problems"? Show the week's three slots, then build or re-cut

The **Broker Problems** lane seeds doubt about the arrangement between an agent and their
current brokerage. Three a week, Tue/Thu/Fri, never gated, never mentions Kale, never names a
firm. Since 2026-09-08 it runs the **Brand Tax register**: direct about what the brand premium
was supposed to buy and what arrived, still category-level, and the close still hands over a
look, never a leave. Decision doc: [`docs/strategy/2026-09-08-brand-tax-register.md`](docs/strategy/2026-09-08-brand-tax-register.md).

1. `git pull` (3 devices), then read the newest `data/broker-problem-briefs/*.md`. If it is
   missing, run `python3 scripts/broker_problems.py plan` right then (offline, no key).
2. Show the three slots as a short numbered list: entry, flavor, rung, receipt status. No preamble.
   A slot marked `already logged` has a finished script in `scripts/broker-problems/`; point at it.
3. D.J. picks a slot. Build it per [`docs/series/broker-problems-standard.md`](docs/series/broker-problems-standard.md)
   through the four passes, out to `scripts/broker-problems/BP-###-slug.md`. If the option carries
   an `Existing script` note, re-cut that script to 60-70 words and heat 4+ instead of redrafting.
4. **Re-verify the receipt at build time.** `Receipt: NEEDED` means no number on camera: run it on
   the viewer's own figure, as a scene, or as a question. Every spoken receipt carries its limit.
5. **Log it** or the entry stays in the pool: `python3 scripts/broker_problems.py log --entry F1
   --script scripts/broker-problems/BP-006-....md --date <post date>`.

The Sunday 7:30am CT routine (`trig_01BbhYR8CmyLVBUQtqopFPDx`) does steps 1-5 for all three slots and commits them; the board mirrors
the files. Full chain: [`docs/automation/broker-problems-engine.md`](docs/automation/broker-problems-engine.md).

## Doing a Chicago Agent Spotlight? Follow the standard

When D.J. says **"spotlight"** (or picks the Chicago Agent Spotlight option in the daily brief), build it per [`docs/series/chicago-agent-spotlight-standard.md`](docs/series/chicago-agent-spotlight-standard.md). Scout one fresh Chicago agent in the news, **verify the social handle before tagging** (never guess), verify every fact to a named source, and never AI-generate the person's face. Frame on the person + the lesson, not the rival brokerage; no poaching tone. Build the full unit (walk-and-talk + companion carousel + verified tags + post-publish DM), then log the carousel to the **Daily Carousels** Notion database (https://app.notion.com/p/27267ba77da64ef5a5033fc1dd992a0a) with the full slide copy in the page body. Judge these on reshares + followers, not saves. Reference: [`scripts/chicago-agent-spotlight/dawn-bremer-2026-07-08.md`](scripts/chicago-agent-spotlight/dawn-bremer-2026-07-08.md).

## Other project defaults

- **Editorial voice:** Read [`docs/editorial-standards.md`](docs/editorial-standards.md) before drafting any script. Universal rules win over series rules.
- **Series standards:** Each series has its own standard in [`docs/series/`](docs/series/). The Inside the Industry standard ([`docs/series/inside-the-industry-standard.md`](docs/series/inside-the-industry-standard.md)) is the primary one.
- **CapCut workflow:** [`docs/capcut-editing-playbook.md`](docs/capcut-editing-playbook.md) — including the music volume rule (10-15%) the AI music prompts are calibrated for.
- **Source rigor for NF:** Every NF claim needs a named source, publication date, and URL or case number. No rounding numbers. No "roughly."
- **Always `git fetch` first** when assessing repo state (D.J. works on this repo from 3 different devices).
