import json, sys, engine as E
from pathlib import Path
n = sys.argv[1]; vers = sys.argv[2:] or ["youtube", "page"]
cfg = json.load(open(f"sp{n}/config.json")); words = E.load_words(cfg["words"])
segs, tl, d = E.plan(cfg, words); E.assign_zooms(cfg, segs, tl)
work = Path(cfg["work"]); work.mkdir(parents=True, exist_ok=True); Path(cfg["out_dir"]).mkdir(parents=True, exist_ok=True)
json.dump({"segs": segs, "timeline": tl, "duration": d, "fillers_cut": cfg.get("_fillers_cut", 0)}, open(work / "plan.json", "w"))
E.render_base(cfg, segs, work / "base.mp4")
for ver in vers:
    vc = dict(cfg); vc["graphics"] = [g for g in cfg["graphics"] if g.get("version") in (None, ver)]
    E.render_overlay(vc, tl, d, work / f"overlay-{ver}.mov", segs=segs)
    E.composite(work / "base.mp4", work / f"overlay-{ver}.mov", Path(cfg["out_dir"]) / f"{cfg['name']}-{ver}.mp4", d)
print(n, "done", round(d, 1), "fillers", cfg.get("_fillers_cut", 0))
