import json, sys, engine as E
for n in sys.argv[1:]:
    cfg = json.load(open(f"sp{n}/config.json")); words = E.load_words(cfg["words"])
    segs, tl, d = E.plan(cfg, words); E.assign_zooms(cfg, segs, tl)
    src = [{"w": x["w"], "s": x["s"], "i": x["i"]} for x in tl]
    bad = 0
    for g in cfg["graphics"]:
        try:
            i = E.find_phrase(src, g["at"], g.get("after", 0)); s0 = tl[i]["s"] + g.get("offset", 0)
            if "until" in g:
                j = E.find_phrase(src, g["until"], s0); e0 = tl[j + len(g["until"].split()) - 1]["e"]
                if e0 - s0 < 0.8 or e0 - s0 > 40: print(n, "odd length", round(e0 - s0, 1), g["type"], g["at"])
        except SystemExit as ex:
            bad += 1; print(n, "GFX", ex)
    for f in cfg.get("fix_phrases", []):
        try: E.find_phrase(src, f["find"], f.get("after", 0))
        except SystemExit as ex: bad += 1; print(n, "FIX", ex)
    print(f"SP-{n}: {len(segs)} shots, {d:.1f}s, problems {bad}")
    if "-t" in sys.argv: print(" ".join(x["w"] for x in tl))
