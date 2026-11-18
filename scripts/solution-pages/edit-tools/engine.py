"""Edit one solution-page video: cut retakes and dead air, jump-cut zooms, word captions, graphics, b-roll.

Usage: python3 engine.py config.json [--preview] [--vertical]
"""
import json, math, os, re, subprocess, sys, hashlib
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = Path(__file__).parent
FONTS = HERE / "fonts"
NAVY, DEEP, GOLD, WHITE = (21, 44, 84), (14, 32, 64), (255, 190, 69), (255, 255, 255)
FPS = 30
SIDE = ("stat", "bubble", "lower", "end")
W, H = 1920, 1080


def font(name, size, weight=None):
    f = ImageFont.truetype(str(FONTS / name), size)
    if weight:
        f.set_variation_by_name(weight)
    return f


# ---------------------------------------------------------------- plan
def load_words(path):
    d = json.load(open(path))
    words = []
    for s in d["segments"]:
        for w in s["words"]:
            t = w["word"].strip()
            if words and re.match(r"^[,.%\-]\S", t + " ") and (t[0] in ",%-" or t[1:2].isdigit()):
                words[-1]["w"] += t
                words[-1]["e"] = w["end"]
                continue
            words.append({"w": t, "s": w["start"], "e": w["end"]})
    return words


def norm(t):
    return re.sub(r"[^a-z0-9']", "", t.lower())


def find_phrase(words, phrase, after=0.0, nth=1):
    """Index of the first word of the nth occurrence of phrase starting at or after time `after`."""
    target = [norm(x) for x in phrase.split()]
    hits = 0
    for i in range(len(words) - len(target) + 1):
        if words[i]["s"] < after:
            continue
        if [norm(words[i + k]["w"]) for k in range(len(target))] == target:
            hits += 1
            if hits == nth:
                return i
    raise SystemExit(f"phrase not found: {phrase!r} after {after}")


def plan(cfg, words):
    removed = set()
    for c in cfg.get("cuts", []):
        a = find_phrase(words, c["from"], c.get("after", 0))
        b = find_phrase(words, c["to"], words[a]["s"]) if c.get("to") else a
        b_end = b + len(c["to"].split()) - 1 if c.get("to") else a + len(c["from"].split()) - 1
        # cut [a, upto) where upto is the start of the phrase we keep, or through b_end
        upto = find_phrase(words, c["keep"], words[a]["s"] + c.get("skip", 0.01)) if c.get("keep") else b_end + 1
        removed.update(range(a, upto))
    if cfg.get("only"):
        kept0 = [i for i in range(len(words)) if i not in removed]
        kw0 = [words[i] for i in kept0]
        keep, pos = set(), 0.0
        for a_, b_ in cfg["only"]:
            ia = find_phrase(kw0, a_, pos)
            ib = find_phrase(kw0, b_, kw0[ia]["s"]) + len(b_.split()) - 1
            keep.update(kept0[ia:ib + 1])
            pos = kw0[ib]["s"]
        removed.update(set(range(len(words))) - keep)
    kept = [i for i in range(len(words)) if i not in removed]
    gap = cfg.get("max_gap", 0.28)
    hard, lim_s, lim_e = set(), {}, {}
    if cfg.get("fillers") and os.path.exists(cfg["fillers"]):
        fd = json.load(open(cfg["fillers"]))
        for sg in fd["segments"]:
            for fw in sg.get("words", []):
                if not re.fullmatch(r"(u+h*m*|u+m+|a+h+|e+r+m*|h+m+|m+)", norm(fw["word"]).replace("'", "")):
                    continue
                fs, fe = fw["start"], fw["end"]
                prior = [k for k in range(len(kept)) if words[kept[k]]["s"] <= fs]
                if not prior or prior[-1] + 1 >= len(kept):
                    continue
                ka = prior[-1]
                wa, wb = words[kept[ka]], words[kept[ka + 1]]
                if fs < wa["s"] + 0.6 * (wa["e"] - wa["s"]) or fe > wb["e"] - 0.05:
                    continue
                wa["e"] = min(wa["e"], fs)
                wb["s"] = max(wb["s"], fe)
                hard.add(kept[ka])
                lim_e[kept[ka]] = fs
                lim_s[kept[ka + 1]] = fe
        cfg["_fillers_cut"] = len(hard)
    pre, post = cfg.get("pad_pre", 0.07), cfg.get("pad_post", 0.13)
    segs, cur = [], [kept[0]]
    for i in kept[1:]:
        prev = cur[-1]
        if i == prev + 1 and prev not in hard and words[i]["s"] - words[prev]["e"] <= gap:
            cur.append(i)
        else:
            segs.append(cur)
            cur = [i]
    segs.append(cur)
    # split long runs at sentence ends so the framing changes every few seconds
    maxlen = cfg.get("max_shot", 4.5)
    kw = [dict(words[i], k=i) for i in kept]
    force = set()
    for g in ([] if cfg.get("vertical") else cfg.get("graphics", [])):
        if g["type"] in SIDE:
            k = find_phrase(kw, g["at"])
            force.add(kept[k])
            if g.get("until"):
                j = find_phrase(kw, g["until"], kw[k]["s"]) + len(g["until"].split())
                if j < len(kept):
                    force.add(kept[j])
    split = []
    for seg in segs:
        cur = [seg[0]]
        for i in seg[1:]:
            if i in force or (words[cur[-1]]["e"] - words[cur[0]]["s"] > maxlen and re.search(r"[.?!,]$", words[cur[-1]]["w"])):
                split.append((cur, True))
                cur = [i]
            else:
                cur.append(i)
        split.append((cur, False))
    segs = split
    out, t = [], 0.0
    for n, (seg, cont) in enumerate(segs):
        w0 = words[seg[0]]
        pre_i = pre
        if cfg.get("long_pre") and (w0["e"] - w0["s"]) < 0.08:   # squashed timestamp: the word really starts earlier
            pre_i = cfg["long_pre"]
        s = max(0.0, w0["s"] - pre_i, lim_s.get(seg[0], 0))
        if pre_i != pre and seg[0] > 0:
            s = max(s, words[seg[0] - 1]["e"] + 0.03)
        e = min(words[seg[-1]]["e"] + post, lim_e.get(seg[-1], 1e9))
        if cont and n + 1 < len(segs):
            e = (words[seg[-1]]["e"] + words[segs[n + 1][0][0]]["s"]) / 2
        if out and (out[-1]["cont"] or s < out[-1]["src_e"]):
            s = out[-1]["src_e"]
        out.append({"words": seg, "src_s": s, "src_e": e, "out_s": t, "cont": cont})
        t += e - s
    out[-1]["src_e"] += cfg.get("tail", 0.45)
    t += cfg.get("tail", 0.45)
    for seg in out:
        seg["out_e"] = seg["out_s"] + seg["src_e"] - seg["src_s"]
    # output-time for every kept word
    timeline = []
    for seg in out:
        for i in seg["words"]:
            w = words[i]
            timeline.append({"i": i, "w": w["w"], "s": seg["out_s"] + w["s"] - seg["src_s"],
                             "e": seg["out_s"] + w["e"] - seg["src_s"]})
    return out, timeline, t


def assign_zooms(cfg, segs, timeline):
    """Alternate framing at every cut; punch in on emphasis phrases."""
    emph = []
    for p in cfg.get("punch", []):
        i = find_phrase([{"w": x["w"], "s": x["s"]} for x in timeline], p)
        emph.append(timeline[i]["s"])
    levels = cfg.get("levels", [1.0, 1.14])
    for n, seg in enumerate(segs):
        seg["zoom"] = levels[n % len(levels)]
        if any(seg["out_s"] - 0.05 <= t < seg["out_e"] for t in emph):
            seg["zoom"] = cfg.get("punch_zoom", 1.32)


# ---------------------------------------------------------------- base render
def crop_for(cfg, z, vertical=False):
    sw, sh = cfg["src_w"], cfg["src_h"]
    fx, fy = cfg["face"]  # face centre as fraction of the source frame
    if vertical:
        h = sh / z
        w = h * 9 / 16
    else:
        w = sw / z
        h = w * 9 / 16
        if h > sh:
            h = sh / z
            w = h * 16 / 9
    x = min(max(fx * sw - w / 2, 0), sw - w)
    # keep the face a little above centre
    y = min(max(fy * sh - h * 0.42, 0), sh - h)
    return int(w) // 2 * 2, int(h) // 2 * 2, int(x), int(y)


def render_base(cfg, segs, out, vertical=False):
    ow, oh = (1080, 1920) if vertical else (W, H)
    parts, labels = [], []
    for n, s in enumerate(segs):
        w, h, x, y = crop_for(cfg, s["zoom"], vertical, s.get("shift") and not vertical)
        d = s["src_e"] - s["src_s"]
        parts.append(f"[0:v]trim={s['src_s']:.3f}:{s['src_e']:.3f},setpts=PTS-STARTPTS,crop={w}:{h}:{x}:{y}," +
                     (f"scale=1080:1280:flags=lanczos,pad=1080:1920:0:640:color=0x152C54," if vertical else f"scale={ow}:{oh}:flags=lanczos,") + f"setsar=1,fps={FPS}[v{n}]")
        fo = max(d - 0.012, 0)
        fin = "" if n and segs[n - 1]["cont"] else "afade=t=in:d=0.012,"
        fout = "" if s["cont"] else f",afade=t=out:st={fo:.3f}:d=0.012"
        parts.append(f"[0:a]atrim={s['src_s']:.3f}:{s['src_e']:.3f},asetpts=PTS-STARTPTS,"
                     f"{fin}anull{fout}[a{n}]")
        labels.append(f"[v{n}][a{n}]")
    parts.append("".join(labels) + f"concat=n={len(segs)}:v=1:a=1[v][a]")
    graph = ";\n".join(parts)
    gfile = Path(out).with_suffix(".graph.txt")
    gfile.write_text(graph)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", cfg["src"], "-filter_complex_script", str(gfile),
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", str(out)], check=True)


# ---------------------------------------------------------------- graphics
def rounded(draw, box, r, fill, outline=None, width=0):
    draw.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def ease(p):
    p = min(max(p, 0), 1)
    return 1 - (1 - p) ** 3


def pop(p):
    """Overshoot pop for scale-ins."""
    p = min(max(p, 0), 1)
    c = 1.70158
    return 1 + (c + 1) * (p - 1) ** 3 + c * (p - 1) ** 2


def text_size(d, txt, f):
    b = d.textbbox((0, 0), txt, font=f)
    return b[2] - b[0], b[3] - b[1]


def wrap(d, txt, f, maxw):
    words, lines, cur = txt.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if text_size(d, t, f)[0] <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    lines.append(cur)
    return lines


class Gfx:
    def __init__(self, cfg, vertical=False):
        self.cfg, self.v = cfg, vertical
        self.cw, self.ch = (1080, 1920) if vertical else (W, H)
        self.cache = {}
        self.broll = {}

    def img(self, path):
        if path not in self.broll:
            self.broll[path] = Image.open(path).convert("RGB")
        return self.broll[path]

    # each draw_* takes (layer, event, local_t, p_in) and draws on layer
    def draw_stat(self, L, ev, lt):
        d = ImageDraw.Draw(L)
        p = ease(lt / 0.35)
        s = pop(lt / 0.45)
        if self.v:
            cx, cy = self.cw // 2, 430
        else:
            cx, cy = 1530, 470
        big = font("BebasNeue.ttf", int((300 if not self.v else 260) * max(s, 0.01)))
        lab = font("Montserrat.ttf", 40 if not self.v else 46, "ExtraBold")
        bw = 640 if not self.v else 900
        # card
        card = Image.new("RGBA", (bw, 520), (0, 0, 0, 0))
        cd = ImageDraw.Draw(card)
        rounded(cd, (0, 0, bw - 1, 519), 36, NAVY + (int(235 * p),), GOLD + (int(255 * p),), 6)
        L.alpha_composite(card, (int(cx - bw / 2), int(cy - 260 + (1 - p) * 60)))
        num = ev["text"]
        tw, th = text_size(d, num, big)
        d.text((cx - tw / 2, cy - 230 + (1 - p) * 60), num, font=big, fill=GOLD + (int(255 * p),))
        lines = wrap(d, ev["label"], lab, bw - 80)
        y = cy + 90 + (1 - p) * 60
        for ln in lines:
            lw, lh = text_size(d, ln, lab)
            d.text((cx - lw / 2, y), ln, font=lab, fill=WHITE + (int(255 * p),))
            y += lh + 14

    def draw_lower(self, L, ev, lt, dur):
        d = ImageDraw.Draw(L)
        p = ease(lt / 0.4) * (1 - ease((lt - dur + 0.35) / 0.35))
        f1 = font("Montserrat.ttf", 44 if not self.v else 48, "ExtraBold")
        f2 = font("Montserrat.ttf", 30 if not self.v else 34, "SemiBold")
        w1, h1 = text_size(d, ev["title"], f1)
        w2, h2 = text_size(d, ev.get("sub", ""), f2)
        bw = max(w1, w2) + 90
        x = (80 if not self.v else 60) - (1 - p) * 120
        y = 560 if not self.v else 1180
        box = Image.new("RGBA", (int(bw), 150), (0, 0, 0, 0))
        bd = ImageDraw.Draw(box)
        rounded(bd, (0, 0, bw - 1, 149), 18, DEEP + (int(235 * p),))
        bd.rectangle((0, 0, 12, 149), fill=GOLD + (int(255 * p),))
        L.alpha_composite(box, (int(x), int(y)))
        d.text((x + 42, y + 22), ev["title"], font=f1, fill=WHITE + (int(255 * p),))
        d.text((x + 42, y + 88), ev.get("sub", ""), font=f2, fill=GOLD + (int(255 * p),))

    def draw_banner(self, L, ev, lt, dur):
        d = ImageDraw.Draw(L)
        p = ease(lt / 0.35) * (1 - ease((lt - dur + 0.3) / 0.3))
        f1 = font("BebasNeue.ttf", 64 if not self.v else 70)
        f2 = font("Montserrat.ttf", 36 if not self.v else 40, "ExtraBold")
        tag, txt = ev["tag"], ev["text"]
        tw, th = text_size(d, tag, f1)
        xw, xh = text_size(d, txt, f2)
        x = 70 if not self.v else (self.cw - (tw + xw + 110)) // 2
        y = 60 - (1 - p) * 80 if not self.v else 250 - (1 - p) * 80
        rounded(d, (x, y, x + tw + 50, y + 90), 16, GOLD + (int(255 * p),))
        d.text((x + 25, y + 14), tag, font=f1, fill=DEEP + (int(255 * p),))
        rounded(d, (x + tw + 40, y + 8, x + tw + xw + 110, y + 82), 14, DEEP + (int(225 * p),))
        d.text((x + tw + 75, y + 22), txt, font=f2, fill=WHITE + (int(255 * p),))

    def draw_bubble(self, L, ev, lt, dur):
        """Phone-style text bubble(s) showing exactly what to send or say."""
        d = ImageDraw.Draw(L)
        p = ease(lt / 0.35) * (1 - ease((lt - dur + 0.3) / 0.3))
        s = pop(lt / 0.45)
        f = font("Inter.ttf", 48 if not self.v else 52, "SemiBold")
        fl = font("Montserrat.ttf", 34 if not self.v else 38, "ExtraBold")
        maxw = 720 if not self.v else 900
        lines = wrap(d, ev["text"], f, maxw - 70)
        lh = text_size(d, "Ag", f)[1] + 16
        bh = lh * len(lines) + 50
        bw = max(text_size(d, l, f)[0] for l in lines) + 70
        if self.v:
            x, y = (self.cw - bw) / 2, 330
        else:
            x, y = 1840 - bw, max(120, 470 - bh / 2)
        label = ev.get("label", "SAY THIS")
        lw, lht = text_size(d, label, fl)
        d.text((x + bw - lw, y - 52), label, font=fl, fill=GOLD + (int(255 * p),))
        bub = Image.new("RGBA", (int(bw) + 30, int(bh) + 30), (0, 0, 0, 0))
        bd = ImageDraw.Draw(bub)
        blue = (10, 132, 255) if ev.get("style", "text") == "text" else (245, 245, 247)
        tcol = WHITE if blue[0] < 100 else (20, 20, 20)
        rounded(bd, (0, 0, bw, bh), 34, blue + (int(250 * p),))
        bd.polygon([(bw - 40, bh - 6), (bw + 18, bh + 22), (bw - 8, bh - 34)], fill=blue + (int(250 * p),))
        yy = 25
        for ln in lines:
            bd.text((35, yy), ln, font=f, fill=tcol + (int(255 * p),))
            yy += lh
        sc = max(s, 0.05)
        bub = bub.resize((max(1, int(bub.width * sc)), max(1, int(bub.height * sc))), Image.LANCZOS)
        L.alpha_composite(bub, (int(x + bw - bub.width + 15), int(y + (bh - bub.height) / 2)))

    def draw_card(self, L, ev, lt, dur):
        """Full-screen title card (step intros, the stakes)."""
        p = ease(lt / 0.18) * (1 - ease((lt - dur + 0.18) / 0.18))
        base = Image.new("RGBA", (self.cw, self.ch), NAVY + (int(255 * p),))
        d = ImageDraw.Draw(base)
        f1 = font("BebasNeue.ttf", 150 if not self.v else 170)
        f2 = font("BebasNeue.ttf", 200 if not self.v else 190)
        s = pop(lt / 0.4)
        y = self.ch / 2 - 200
        if ev.get("tag"):
            tw, th = text_size(d, ev["tag"], f1)
            d.text(((self.cw - tw) / 2, y), ev["tag"], font=f1, fill=GOLD + (int(255 * p),))
            y += 170
        f2s = font("BebasNeue.ttf", int((200 if not self.v else 190) * max(s, 0.05)))
        for ln in wrap(d, ev["text"], f2, self.cw - 200):
            lw, lh = text_size(d, ln, f2s)
            d.text(((self.cw - lw) / 2, y), ln, font=f2s, fill=WHITE + (int(255 * p),))
            y += 190
        L.alpha_composite(base)

    def draw_broll(self, L, ev, lt, dur):
        im = self.img(ev["image"])
        p = ease(lt / 0.15) * (1 - ease((lt - dur + 0.15) / 0.15))
        z = 1.04 + 0.08 * (lt / max(dur, 0.1))  # slow push
        tw, th = self.cw, self.ch
        r = max(tw / im.width, th / im.height) * z
        rw, rh = int(im.width * r), int(im.height * r)
        x0 = (rw - tw) // 2
        y0 = (rh - th) // 2
        fr = im.resize((rw, rh), Image.BILINEAR).crop((x0, y0, x0 + tw, y0 + th)).convert("RGBA")
        fr.putalpha(int(255 * p))
        L.alpha_composite(fr)

    def draw_end(self, L, ev, lt, dur):
        d = ImageDraw.Draw(L)
        p = ease(lt / 0.35)
        s = pop(lt / 0.5)
        f1 = font("BebasNeue.ttf", int(110 * max(s, 0.05)))
        f2 = font("Montserrat.ttf", 40, "ExtraBold")
        bw, bh = (1360, 300) if not self.v else (940, 340)
        x = (self.cw - bw) / 2
        y = (120 if not self.v else 260) - (1 - p) * 60
        rounded(d, (x, y, x + bw, y + bh), 36, NAVY + (int(240 * p),), GOLD + (int(255 * p),), 6)
        tw, th = text_size(d, ev["text"], f1)
        d.text(((self.cw - tw) / 2, y + 40), ev["text"], font=f1, fill=GOLD + (int(255 * p),))
        for k, ln in enumerate(wrap(d, ev["sub"], f2, bw - 80)):
            lw, lh = text_size(d, ln, f2)
            d.text(((self.cw - lw) / 2, y + 175 + k * 56), ln, font=f2, fill=WHITE + (int(255 * p),))

    # captions
    def draw_caption(self, L, chunk, active, lt_word):
        d = ImageDraw.Draw(L)
        size0 = 76 if not self.v else 88
        words = [w.upper() for w in chunk]
        for size in (size0, int(size0 * 0.86), int(size0 * 0.74), int(size0 * 0.62), int(size0 * 0.5)):
            f = font("Montserrat.ttf", size, "Black")
            space = text_size(d, " ", f)[0] + 6
            widths = [text_size(d, w, f)[0] for w in words]
            total = sum(widths) + space * (len(words) - 1)
            if total <= self.cw - 110:
                break
        fa = font("Montserrat.ttf", int(size * (1 + 0.12 * (1 - ease(lt_word / 0.12)))), "Black")
        x = (self.cw - total) / 2
        y = (self.ch - 215) if not self.v else 1500
        for k, w_ in enumerate(words):
            ff = fa if k == active else f
            col = GOLD if k == active else WHITE
            ww, wh = text_size(d, w_, ff)
            dx = x + (widths[k] - ww) / 2
            dy = y - (wh - text_size(d, w_, f)[1]) / 2
            d.text((dx, dy), w_, font=ff, fill=col, stroke_width=9 if not self.v else 10, stroke_fill=(0, 0, 0))
            x += widths[k] + space


def caption_chunks(timeline, fixes, maxw=3):
    """Group words into 1-3 word chunks, breaking at punctuation and at cuts."""
    chunks, cur = [], []
    for k, w in enumerate(timeline):
        txt = fixes.get(str(w["i"]), w["w"])
        if txt == "":
            continue
        cur.append({**w, "t": txt})
        end_punct = re.search(r"[.?!,:]$", txt)
        nxt = timeline[k + 1] if k + 1 < len(timeline) else None
        gap = (nxt["s"] - w["e"]) if nxt else 9
        if len(cur) >= maxw or end_punct or gap > 0.3 or nxt is None:
            chunks.append(cur)
            cur = []
    if cur:
        chunks.append(cur)
    out = []
    for c in chunks:
        out.append({"s": c[0]["s"], "e": c[-1]["e"], "words": c})
    for a, b in zip(out, out[1:]):
        a["e"] = max(a["e"], min(b["s"], a["e"] + 0.25))
    return out


def strip_punct(t):
    return re.sub(r"[.,!?;:]+$", "", t).replace('"', "")


def render_overlay(cfg, timeline, duration, out, vertical=False, segs=None):
    g = (GfxV if vertical else Gfx)(cfg, vertical)
    events = resolve_events(cfg, timeline, duration)
    g.segs = segs or []
    fixes = dict(cfg.get("fixes", {}))
    src = [{"w": x["w"], "s": x["s"], "i": x["i"]} for x in timeline]
    for fx in cfg.get("fix_phrases", []):
        k = _lenient_find(cfg, src, fx["find"], fx.get("after", 0))
        if k is None:
            continue
        for n, new in enumerate(fx["to"].split("|")):
            fixes[str(src[k + n]["i"])] = new
    chunks = caption_chunks(timeline, fixes)
    frames_dir = Path(out).with_suffix("").resolve()
    frames_dir.mkdir(exist_ok=True)
    nframes = int(math.ceil(duration * FPS))
    order = {"broll": 0, "card": 1, "stat": 2, "lower": 3, "banner": 3, "bubble": 4, "end": 5}
    concat, last_key, last_file, run = [], None, None, 0
    ci = 0
    blank = frames_dir / "blank.png"
    Image.new("RGBA", (g.cw, g.ch), (0, 0, 0, 0)).save(blank)
    for fno in range(nframes):
        t = fno / FPS
        act = [e for e in events if e["s"] <= t < e["e"]]
        act.sort(key=lambda e: order[e["type"]])
        full = (not vertical) and any(e["type"] == "card" and t - e["s"] > 0.18 and e["e"] - t > 0.18 for e in act)
        while ci < len(chunks) - 1 and chunks[ci]["e"] <= t:
            ci += 1
        cap = None
        c = chunks[ci] if chunks else None
        if c and c["s"] <= t < c["e"] and not full and not cfg.get("no_captions"):
            k = max([n for n, w in enumerate(c["words"]) if w["s"] <= t] or [0])
            cap = (ci, k, min(int((t - c["words"][k]["s"]) * FPS), 5))
        anim = []
        for e in act:
            lt = t - e["s"]
            dur = e["e"] - e["s"]
            moving = lt < 0.6 or dur - lt < 0.4 or e["type"] == "broll"
            anim.append((events.index(e), int(lt * FPS) if moving else -1))
        key = (tuple(anim), cap, g.shifted(t) if act else False)
        if key != last_key:
            if last_key is not None:
                concat.append((last_file, run / FPS))
            if not anim and cap is None and not vertical:
                f = blank
            else:
                L = Image.new("RGBA", (g.cw, g.ch), (0, 0, 0, 0))
                if vertical:
                    g.draw_frame(L, act, t)
                for e in ([] if vertical else act):
                    lt, dur = t - e["s"], e["e"] - e["s"]
                    getattr(g, "draw_" + e["type"])(L, e, lt, dur) if e["type"] != "stat" else g.draw_stat(L, e, lt)
                if cap:
                    c = chunks[cap[0]]
                    g.draw_caption(L, [strip_punct(w["t"]) for w in c["words"]], cap[1],
                                   t - c["words"][cap[1]]["s"])
                f = frames_dir / f"f{fno:05d}.png"
                L.save(f, compress_level=1)
            last_key, last_file, run = key, f, 1
        else:
            run += 1
    concat.append((last_file, run / FPS))
    lst = frames_dir / "list.txt"
    with open(lst, "w") as fh:
        for f, dsec in concat:
            fh.write(f"file '{f}'\nduration {dsec:.5f}\n")
        fh.write(f"file '{concat[-1][0]}'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-r", str(FPS),
                    "-c:v", "qtrle", "-pix_fmt", "argb", str(out)], check=True)


def composite(base, overlay, out, duration):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(base), "-i", str(overlay), "-filter_complex",
                    "[0:v][1:v]overlay=0:0:eof_action=pass:format=auto,format=yuv420p[v];"
                    "[0:a]loudnorm=I=-14:TP=-1.5:LRA=9[a]",
                    "-map", "[v]", "-map", "[a]", "-t", f"{duration:.3f}", "-c:v", "libx264", "-preset", "medium",
                    "-crf", "18", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", str(out)],
                   check=True)



def resolve_events(cfg, timeline, duration):
    tl = [{"w": x["w"], "s": x["s"]} for x in timeline]
    events = []
    for ev in cfg.get("graphics", []):
        e = dict(ev)
        if "at" in e:
            i = find_phrase(tl, e["at"], e.get("after", 0))
            e["s"] = timeline[i]["s"] + e.get("offset", 0)
        if "until" in e:
            j = find_phrase(tl, e["until"], e["s"])
            e["e"] = timeline[j + len(e["until"].split()) - 1]["e"] + e.get("tail", 0.15)
        elif "dur" in e:
            e["e"] = e["s"] + e["dur"]
        else:
            e["e"] = duration
        events.append(e)
    return events


def assign_zooms(cfg, segs, timeline):
    """Alternate framing at every cut; punch in on emphasis; slide the speaker left while a side graphic is up."""
    tl = [{"w": x["w"], "s": x["s"]} for x in timeline]
    emph = [timeline[find_phrase(tl, p)]["s"] for p in cfg.get("punch", [])]
    dur = segs[-1]["out_e"]
    side = [e for e in resolve_events(cfg, timeline, dur) if e["type"] in SIDE]
    levels = cfg.get("levels", [1.0, 1.14])
    for n, seg in enumerate(segs):
        mid = (seg["out_s"] + seg["out_e"]) / 2
        seg["shift"] = any(e["s"] - 0.05 <= mid < e["e"] for e in side)
        if seg["shift"]:
            seg["zoom"] = [1.25, 1.36][n % 2]
        else:
            seg["zoom"] = levels[n % len(levels)]
            if any(seg["out_s"] - 0.05 <= t < seg["out_e"] for t in emph):
                seg["zoom"] = cfg.get("punch_zoom", 1.32)


def crop_for(cfg, z, vertical=False, shift=False):
    sw, sh = cfg["src_w"], cfg["src_h"]
    fx, fy = cfg["face"]
    if vertical:
        h = sh / z
        w = h * 9 / 16
    else:
        w = sw / z
        h = w * 9 / 16
        if h > sh:
            h = sh / z
            w = h * 16 / 9
    x = min(max(fx * sw - w * (0.32 if shift else 0.5), 0), sw - w)
    y = min(max(fy * sh - h * 0.42, 0), sh - h)
    return int(w) // 2 * 2, int(h) // 2 * 2, int(x), int(y)


def _shifted(self, t):
    return any(s["out_s"] <= t < s["out_e"] and s.get("shift") for s in getattr(self, "segs", []))


def _right_card(self, L, p, lines, top=None, width=760, pad=44, gap=16, border=True):
    """lines: list of (text, font, colour). Card hugs the right edge, clear of the speaker."""
    d = ImageDraw.Draw(L)
    rows = []
    for txt, f, col in lines:
        for ln in wrap(d, txt, f, width - 2 * pad):
            rows.append((ln, f, col, d.textbbox((0, 0), "Ag", font=f)[3]))
    h = sum(r[3] for r in rows) + gap * (len(rows) - 1) + 2 * pad
    x1 = self.cw - 60
    x0 = x1 - width
    y0 = (top if top is not None else (self.ch - 200 - h) / 2 + 40) + (1 - p) * 50
    a = int(255 * p)
    box = Image.new("RGBA", (width, int(h)), (0, 0, 0, 0))
    bd = ImageDraw.Draw(box)
    rounded(bd, (0, 0, width - 1, int(h) - 1), 30, NAVY + (int(238 * p),), (GOLD + (a,)) if border else None, 6 if border else 0)
    L.alpha_composite(box, (int(x0), int(y0)))
    y = y0 + pad
    for ln, f, col, lh in rows:
        w_ = d.textlength(ln, font=f)
        d.text((x0 + (width - w_) / 2, y), ln, font=f, fill=col + (a,))
        y += lh + gap


def _draw_stat(self, L, ev, lt):
    p = ease(lt / 0.35)
    if self.v:
        return _right_card_v(self, L, p, ev)
    lines = [(ev["text"], font("BebasNeue.ttf", 250 if len(ev["text"]) <= 6 else 200), GOLD),
             (ev["label"], font("Montserrat.ttf", 40, "ExtraBold"), WHITE)]
    if ev.get("source"):
        lines.append(("Source: " + ev["source"], font("Montserrat.ttf", 26, "SemiBold"), (190, 200, 220)))
    _right_card(self, L, p, lines, width=700)


def _draw_lower(self, L, ev, lt, dur):
    p = ease(lt / 0.4) * (1 - ease((lt - dur + 0.35) / 0.35))
    _right_card(self, L, p, [(ev["title"], font("BebasNeue.ttf", 110), GOLD),
                             (ev.get("sub", ""), font("Montserrat.ttf", 36, "ExtraBold"), WHITE)], width=700)


def _draw_end(self, L, ev, lt, dur):
    p = ease(lt / 0.35)
    _right_card(self, L, p, [(ev["text"], font("BebasNeue.ttf", 120), GOLD),
                             (ev["sub"], font("Montserrat.ttf", 38, "ExtraBold"), WHITE)], width=720)


def _draw_banner(self, L, ev, lt, dur):
    """Small stacked chip in the top corner on the side away from the speaker's head."""
    d = ImageDraw.Draw(L)
    p = ease(lt / 0.35) * (1 - ease((lt - dur + 0.3) / 0.3))
    a = int(255 * p)
    f1 = font("BebasNeue.ttf", 58)
    f2 = font("Montserrat.ttf", 30, "ExtraBold")
    right = self.shifted(ev["s"] + lt)
    maxw = 520
    lines = wrap(d, ev["text"], f2, maxw - 50)
    tw = d.textlength(ev["tag"], font=f1) + 44
    bw = max(d.textlength(l, font=f2) for l in lines) + 50
    bh = 44 * len(lines) + 30
    y = 46 - (1 - p) * 70
    x = (self.cw - 60 - max(tw, bw)) if right else 60
    rounded(d, (x, y, x + tw, y + 78), 14, GOLD + (a,))
    d.text((x + 22, y + 10), ev["tag"], font=f1, fill=DEEP + (a,))
    rounded(d, (x, y + 88, x + bw, y + 88 + bh), 14, DEEP + (int(232 * p),))
    for k, ln in enumerate(lines):
        d.text((x + 25, y + 100 + k * 44), ln, font=f2, fill=WHITE + (a,))


def _draw_bubble(self, L, ev, lt, dur):
    d = ImageDraw.Draw(L)
    p = ease(lt / 0.35) * (1 - ease((lt - dur + 0.3) / 0.3))
    s_ = pop(lt / 0.45)
    size = 46 if len(ev["text"]) <= 110 else 38
    f = font("Inter.ttf", size, "SemiBold")
    fl = font("Montserrat.ttf", 32, "ExtraBold")
    maxw = 700
    lines = wrap(d, ev["text"], f, maxw - 70)
    lh = size + 18
    bh = lh * len(lines) + 46
    bw = max(d.textlength(l, font=f) for l in lines) + 70
    x = self.cw - 80 - bw
    y = max(300, 540 - bh / 2)
    label = ev.get("label", "SAY THIS")
    a = int(255 * p)
    lw = d.textlength(label, font=fl)
    rounded(d, (x + bw - lw - 36, y - 62, x + bw, y - 12), 12, GOLD + (a,))
    d.text((x + bw - lw - 18, y - 56), label, font=fl, fill=DEEP + (a,))
    bub = Image.new("RGBA", (int(bw) + 30, int(bh) + 30), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bub)
    blue = (10, 132, 255)
    rounded(bd, (0, 0, bw, bh), 34, blue + (int(250 * p),))
    bd.polygon([(bw - 40, bh - 6), (bw + 18, bh + 22), (bw - 8, bh - 34)], fill=blue + (int(250 * p),))
    yy = 21
    for ln in lines:
        bd.text((35, yy), ln, font=f, fill=WHITE + (a,))
        yy += lh
    sc = max(s_, 0.05)
    bub = bub.resize((max(1, int(bub.width * sc)), max(1, int(bub.height * sc))), Image.LANCZOS)
    L.alpha_composite(bub, (int(x + bw - bub.width + 15), int(y + (bh - bub.height) / 2)))


Gfx.shifted = _shifted
Gfx.draw_stat = _draw_stat
Gfx.draw_lower = _draw_lower
Gfx.draw_end = _draw_end
Gfx.draw_banner = _draw_banner
Gfx.draw_bubble = _draw_bubble



def _lenient_find(cfg, tl, phrase, after=0.0):
    try:
        return find_phrase(tl, phrase, after)
    except SystemExit:
        if cfg.get("lenient"):
            return None
        raise


def resolve_events(cfg, timeline, duration):
    tl = [{"w": x["w"], "s": x["s"]} for x in timeline]
    events = []
    for ev in cfg.get("graphics", []):
        e = dict(ev)
        if "at" in e:
            i = _lenient_find(cfg, tl, e["at"], e.get("after", 0))
            if i is None:
                continue
            e["s"] = timeline[i]["s"] + e.get("offset", 0)
        elif "last" in e:
            e["s"] = duration - e["last"]
        if "until" in e:
            j = _lenient_find(cfg, tl, e["until"], e["s"])
            if j is None:
                continue
            e["e"] = timeline[j + len(e["until"].split()) - 1]["e"] + e.get("tail", 0.15)
        elif "dur" in e:
            e["e"] = e["s"] + e["dur"]
        else:
            e["e"] = duration
        events.append(e)
    return events


_assign_h = assign_zooms


def assign_zooms(cfg, segs, timeline):
    if not cfg.get("vertical"):
        return _assign_h(cfg, segs, timeline)
    tl = [{"w": x["w"], "s": x["s"]} for x in timeline]
    emph = [timeline[i]["s"] for i in (_lenient_find(cfg, tl, p) for p in cfg.get("punch", [])) if i is not None]
    for n, seg in enumerate(segs):
        seg["shift"] = False
        seg["zoom"] = [1.0, 1.12][n % 2]
        if any(seg["out_s"] - 0.05 <= t < seg["out_e"] for t in emph):
            seg["zoom"] = 1.24


_crop_h = crop_for


def crop_for(cfg, z, vertical=False, shift=False):
    if not vertical:
        return _crop_h(cfg, z, False, shift)
    sw, sh = cfg["src_w"], cfg["src_h"]
    fx, fy = cfg["face"]
    h = sh / z
    w = h * 1080 / 1280
    x = min(max(fx * sw - w / 2, 0), sw - w)
    y = min(max(fy * sh - h * 0.42, 0), sh - h)
    return int(w) // 2 * 2, int(h) // 2 * 2, int(x), int(y)


class GfxV(Gfx):
    """Vertical: a navy panel (top 640px) carries every graphic; the speaker sits below it, untouched."""
    PH = 640

    def fit(self, d, txt, name, size, maxw, weight=None):
        while size > 30:
            f = font(name, size, weight)
            if d.textlength(txt, font=f) <= maxw:
                return f
            size -= 6
        return font(name, size, weight)

    def centered(self, d, rows, top, bottom, a=255, gap=14):
        hs = [d.textbbox((0, 0), "Ag", font=f)[3] for _, f, _ in rows]
        total = sum(hs) + gap * (len(rows) - 1)
        y = top + (bottom - top - total) / 2
        for (txt, f, col), h in zip(rows, hs):
            d.text(((self.cw - d.textlength(txt, font=f)) / 2, y), txt, font=f, fill=col + (a,))
            y += h + gap

    def draw_frame(self, L, act, t):
        d = ImageDraw.Draw(L)
        d.rectangle((0, self.PH - 8, self.cw, self.PH), fill=GOLD + (255,))
        by = {}
        for e in act:
            by[e["type"]] = e
        top = 170
        chip = by.get("banner")
        if chip and "broll" not in by and "card" not in by and "stat" not in by:
            f1 = font("BebasNeue.ttf", 60)
            tw = d.textlength(chip["tag"], font=f1) + 48
            x = (self.cw - tw) / 2
            rounded(d, (x, top, x + tw, top + 80), 14, GOLD + (255,))
            d.text((x + 24, top + 10), chip["tag"], font=f1, fill=DEEP + (255,))
            top += 100
        if "broll" in by:
            e = by["broll"]
            lt, dur = t - e["s"], e["e"] - e["s"]
            im = self.img(e["image"])
            z = 1.04 + 0.08 * (lt / max(dur, 0.1))
            r = max(self.cw / im.width, (self.PH - 8) / im.height) * z
            rw, rh = int(im.width * r), int(im.height * r)
            fr = im.resize((rw, rh), Image.BILINEAR).crop(((rw - self.cw) // 2, (rh - self.PH + 8) // 2,
                                                           (rw - self.cw) // 2 + self.cw, (rh - self.PH + 8) // 2 + self.PH - 8))
            L.paste(fr, (0, 0))
        elif "card" in by:
            e = by["card"]
            s_ = pop((t - e["s"]) / 0.4)
            f2 = self.fit(d, e["text"], "BebasNeue.ttf", int(170 * max(s_, 0.3)), 980)
            self.centered(d, [(e.get("tag", ""), font("BebasNeue.ttf", 110), GOLD), (e["text"], f2, WHITE)], 170, self.PH - 20)
        elif "stat" in by:
            e = by["stat"]
            s_ = pop((t - e["s"]) / 0.45)
            fl = font("Montserrat.ttf", 40, "ExtraBold")
            rows = [(e["text"], font("BebasNeue.ttf", int(230 * max(s_, 0.3))), GOLD)]
            rows += [(ln, fl, WHITE) for ln in wrap(d, e["label"], fl, 960)]
            if e.get("source"):
                rows.append(("Source: " + e["source"], font("Montserrat.ttf", 26, "SemiBold"), (190, 200, 220)))
            self.centered(d, rows, 150, self.PH - 16, gap=8)
        elif "bubble" in by:
            e = by["bubble"]
            lt = t - e["s"]
            size = 46 if len(e["text"]) <= 110 else 36
            f = font("Inter.ttf", size, "SemiBold")
            lines = wrap(d, e["text"], f, 900)
            lh = size + 16
            bh = lh * len(lines) + 44
            bw = max(d.textlength(l, font=f) for l in lines) + 70
            x = (self.cw - bw) / 2
            y = top + 60 + max(0, (self.PH - 30 - top - 60 - bh) / 2)
            fl = font("Montserrat.ttf", 30, "ExtraBold")
            lab = e.get("label", "SAY THIS")
            lw = d.textlength(lab, font=fl)
            rounded(d, (x + bw - lw - 36, y - 56, x + bw, y - 10), 12, GOLD + (255,))
            d.text((x + bw - lw - 18, y - 51), lab, font=fl, fill=DEEP + (255,))
            a = int(255 * ease(lt / 0.25))
            rounded(d, (x, y, x + bw, y + bh), 32, (10, 132, 255, a))
            yy = y + 20
            for ln in lines:
                d.text((x + 35, yy), ln, font=f, fill=WHITE + (a,))
                yy += lh
        elif "end" in by:
            e = by["end"]
            fl = font("Montserrat.ttf", 40, "ExtraBold")
            rows = [(e["text"], self.fit(d, e["text"], "BebasNeue.ttf", 130, 980), GOLD)] + [(ln, fl, WHITE) for ln in wrap(d, e["sub"], fl, 940)]
            self.centered(d, rows, 170, self.PH - 20)
        elif chip:
            fb = font("BebasNeue.ttf", 120)
            self.centered(d, [(ln.upper(), fb, WHITE) for ln in wrap(d, chip["text"].upper(), fb, 980)], top, self.PH - 16, gap=0)
        else:
            a_, b_, c_ = self.cfg["v_title"]
            rows = [(a_, self.fit(d, a_, "BebasNeue.ttf", 120, 980), WHITE), (b_, self.fit(d, b_, "BebasNeue.ttf", 190, 980), GOLD),
                    (c_, self.fit(d, c_, "BebasNeue.ttf", 120, 980), WHITE)]
            self.centered(d, rows, top, self.PH - 16, gap=0)


if __name__ == "__main__":
    cfg = json.load(open(sys.argv[1]))
    words = load_words(cfg["words"])
    segs, timeline, dur = plan(cfg, words)
    assign_zooms(cfg, segs, timeline)
    work = Path(cfg["work"])
    work.mkdir(parents=True, exist_ok=True)
    json.dump({"segs": segs, "timeline": timeline, "duration": dur}, open(work / "plan.json", "w"), indent=1)
    print(f"{len(segs)} segments, {dur:.1f}s (source {words[-1]['e']:.1f}s)")
    if "--plan" in sys.argv:
        sys.exit()
    for version in cfg.get("versions", [{"name": "youtube"}]):
        vcfg = dict(cfg)
        vcfg["graphics"] = [g for g in cfg["graphics"] if g.get("version") in (None, version["name"])]
        base = work / "base.mp4"
        if not base.exists() or "--rebase" in sys.argv:
            render_base(cfg, segs, base)
        ov = work / f"overlay-{version['name']}.mov"
        render_overlay(vcfg, timeline, dur, ov, segs=segs)
        composite(base, ov, Path(cfg["out_dir"]) / f"{cfg['name']}-{version['name']}.mp4", dur)
        print("wrote", version["name"])
