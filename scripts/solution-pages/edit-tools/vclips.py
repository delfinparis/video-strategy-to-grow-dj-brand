import json, sys, engine as E
from pathlib import Path
ONLY = {
 "01": [["Half a typical", "from strangers"], ["Your next deals", "in months"], ["Step one Open", "next month"], ["step two Text", "Either way is fine"]],
 "21": [["Almost 9 in", "the same agent"], ["Both of you know", "they forget you"], ["Step 2 ask", "connect you to"]],
 "25": [["Almost half of", "listing descriptions right"], ["it's wrong that anyone", "AI does"], ["So step one make", "in your voice"]],
 "27": [["Half of Realtors", "where you fit"], ["Step one get your", "one of them"]],
 "28": [["New agents most", "on your logo"], ["Step one tell", "me a favor"]],
 "29": [["In their first", "before expenses"], ["So step two do", "90 days early"]],
 "30": [["Two in three", "to a veteran"], ["You still feel", "a fraud"], ["Step two say it", "last two years"]]}
TITLE = {'01': ("YOUR LEADS", "ARE IN", "YOUR PHONE"), '21': ("THEY SAID", "YES.", "THEN VANISHED"), '25': ("AI ISN'T", "BAD.", "YOUR PROMPT IS"),
         '27': ("QUIT OR", "STAY?", "DO THIS MATH"), '28': ("SKIP THE", "LOGO.", "TEXT 100 FIRST"), '29': ("NEW AGENT PAY:", "$8,000", "THE FIX"), '30': ("MOST BUYERS", "MEET", "ONE AGENT")}
def vcfg(n):
    cfg = json.load(open(f"sp{n}/config.json"))
    cfg.update(vertical=True, lenient=True, only=ONLY[n], v_title=TITLE[n])
    cfg["graphics"] = [g for g in cfg["graphics"] if g["type"] not in ("end", "lower")]
    cfg["graphics"].append({"type": "end", "last": 3.2, "text": "WATCH THE FULL VIDEO", "sub": "Every step, plus the free one-pager."})
    return cfg


if __name__ == "__main__":
    for n in sys.argv[1:]:
        if n.startswith("-"): continue
        cfg = vcfg(n)
        words = E.load_words(cfg["words"]); segs, tl, d = E.plan(cfg, words); E.assign_zooms(cfg, segs, tl)
        print(n, f"{d:.1f}s", len(segs), "shots")
        if "--plan" in sys.argv: continue
        work = Path(cfg["work"]); out = Path(cfg["out_dir"]) / f"{cfg['name']}-vertical.mp4"
        E.render_base(cfg, segs, work / "vbase.mp4", vertical=True)
        E.render_overlay(cfg, tl, d, work / "voverlay.mov", vertical=True, segs=segs)
        E.composite(work / "vbase.mp4", work / "voverlay.mov", out, d)
        print("wrote", out)
