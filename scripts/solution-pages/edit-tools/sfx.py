"""Build a quiet sound-effects track from a video's graphic cues and mix it under the voice (video stream copied)."""
import json, sys, subprocess, wave
import numpy as np
import engine as E
SR = 48000
rng = np.random.default_rng(7)

def env(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(t / a, 1) * np.exp(-np.maximum(t - a, 0) / d)

def whoosh(dur=0.45):
    n = int(dur * SR); x = rng.standard_normal(n)
    X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR)
    X *= np.exp(-((np.log(f + 1) - np.log(1800)) ** 2) / 0.9)          # soft band around 1.8 kHz
    y = np.fft.irfft(X, n); t = np.arange(n) / n
    return y / np.abs(y).max() * np.sin(np.pi * t) ** 2

def pop():
    n = int(0.12 * SR); t = np.arange(n) / SR
    f = 520 * np.exp(-t * 14) + 180
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.003, 0.03)

def ding():
    n = int(0.9 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1318.5 * t) + 0.5 * np.sin(2 * np.pi * 1975.5 * t) + 0.25 * np.sin(2 * np.pi * 2637 * t)) * env(n, 0.004, 0.22) / 1.75

def tick():
    n = int(0.05 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 2200 * t) * env(n, 0.001, 0.009)

def rise():
    n = int(0.5 * SR); t = np.arange(n) / SR
    f = 300 + 900 * (t / 0.5) ** 2
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / 0.5) ** 2 * 0.6 + whoosh(0.5) * 0.5

SOUNDS = {"card": (whoosh(), 0.20, -0.12), "stat": (rise(), 0.16, -0.25), "bubble": (pop(), 0.22, 0.0), "broll": (whoosh(0.3), 0.10, -0.08),
          "lower": (tick(), 0.12, 0.0), "banner_skip": (tick(), 0.14, 0.0), "end": (ding(), 0.13, 0.0)}

def track(events, dur):
    out = np.zeros(int((dur + 1) * SR))
    for e in events:
        k = e["type"]
        if k == "banner":
            if e.get("tag") not in ("SKIP IT", "DO IT"): continue
            k = "banner_skip"
        if k not in SOUNDS: continue
        snd, gain, off = SOUNDS[k]
        i = max(0, int((e["s"] + off) * SR)); j = min(len(out), i + len(snd))
        out[i:j] += snd[: j - i] * gain
    return np.clip(out, -1, 1)

def apply(video, events, dur, out):
    tr = track(events, dur); wav = out + ".sfx.wav"
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((tr * 32767).astype("<i2").tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", wav, "-filter_complex",
                    "[1:a]aformat=channel_layouts=stereo[s];[0:a][s]amix=inputs=2:duration=first:normalize=0[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)

if __name__ == "__main__":
    n, video, out = sys.argv[1:4]; vertical = "--vertical" in sys.argv
    cfg = json.load(open(f"sp{n}/config.json"))
    if vertical:
        import vclips
        cfg = vclips.vcfg(n)
    words = E.load_words(cfg["words"]); segs, tl, d = E.plan(cfg, words)
    ev = [e for e in E.resolve_events(cfg, tl, d) if e.get("version") in (None, "youtube")]
    if vertical:
        ev = [e for e in ev if e["type"] != "lower"]
    apply(video, ev, d, out); print("sfx", out)
