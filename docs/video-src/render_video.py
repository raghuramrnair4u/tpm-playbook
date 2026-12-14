#!/usr/bin/env python3
"""Rebuild the narrated TPM Playbook overview video.

Pipeline (all steps run by default):
  1. timing  - read words.json (word timestamps of narration.mp3) and map each
               scene's animation cues to the spoken words -> timing.json
  2. film    - load scenes.html in headless Chrome (Playwright), step each scene's
               clock through the warped timeline, pipe JPEG frames to ffmpeg -> parts/
  3. audio   - place each narration paragraph under its scene, add a quiet ducked
               pad, loudness-normalize -> mix_norm.wav
  4. mux     - join scenes and add the soundtrack -> tpm-playbook-overview.mp4

Needs: Python 3, numpy, playwright (+ Chrome/Chromium), ffmpeg.

    python3 render_video.py                # everything
    python3 render_video.py timing film    # selected steps

To re-narrate: generate new speech for the paragraphs in narration.md (ElevenLabs
voice "Mentor - Warm eLearning Narrator", voice_id Rc3j8GOnxxctmITD7VzY, model
eleven_v4), save it as narration.mp3, transcribe it with word timestamps into
words.json (list of {text,start,end}), update para_times.json (start of each of
the 12 paragraphs), then run all steps. If a scene's wording changes, update its
cue words in CUES below.
"""
import bisect, json, math, os, re, shutil, subprocess, sys, time, wave

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
FPS, LEAD, TAIL = 30, 0.8, 0.9
IDS = [f"s{i}" for i in range(1, 13)]

# Scene cue map: (animation time in scenes.html, paragraph number, spoken word, nth occurrence, offset seconds)
CUES = {
    "s2": [(1.0, 2, "artifacts", 1, -0.2), (6.6, 2, "writing", 1, 0), (7.6, 2, "keeping", 1, 0), (8.2, 2, "same", 1, 0)],
    "s3": [(1.1, 3, "twenty", 1, -0.3), (6.4, 3, "each", 1, 0)],
    "s4": [(1.6, 4, "twelve", 1, -0.3), (5.6, 4, "hard", 1, 0)],
    "s5": [(1.6, 5, "september", 1, -0.6), (4.0, 5, "backward", 1, 0), (8.6, 5, "forward", 1, 0), (13.6, 5, "float", 1, 0), (16.2, 5, "critical", 1, 0)],
    "s6": [(0.8, 6, "small", 1, 0), (3.8, 6, "writes", 1, 0), (8.9, 6, "critical", 1, 0), (14.0, 6, "gantt", 1, 0)],
    "s7": [(1.4, 7, "ranks", 1, 0), (8.6, 7, "monday's", 1, 0)],
    "s8": [(1.2, 8, "monday", 1, 0), (1.65, 8, "tuesday", 1, 0), (2.1, 8, "wednesday", 1, 0), (2.55, 8, "thursday", 1, 0),
           (3.0, 8, "friday", 1, 0), (7.2, 8, "three", 1, 0), (9.4, 8, "ok", 1, 0)],
    "s9": [(1.0, 9, "clone", 1, 0), (2.6, 9, "copy", 1, 0), (4.2, 9, "then", 1, 0), (5.6, 9, "sheet", 1, 0.6)],
    "s10": [(0.3, 10, "paste", 1, -0.2), (2.0, 10, "reads", 1, 0), (4.1, 10, "checks", 1, 0), (5.4, 10, "drafts", 1, 0)],
    "s11": [(1.2, 11, "postmortem", 1, 0), (2.0, 11, "work", 1, 0), (2.8, 11, "dependency", 1, 0), (3.6, 11, "program", 1, 0),
            (4.4, 11, "status", 1, 0), (5.2, 11, "executive", 1, 0), (6.4, 11, "executive", 1, 1.6)],
}


def step_timing():
    words = [w for w in json.load(open("words.json")) if w.get("type", "word") == "word"]
    P = json.load(open("para_times.json"))
    starts = [p["start"] for p in P[:12]]
    final_end = P[12]["end"] if len(P) > 12 else words[-1]["end"]
    idx = [next(i for i, w in enumerate(words) if abs(w["start"] - s) < 1e-6) for s in starts] + [len(words)]

    def wt(p, word, n, off):
        c = 0
        for w in words[idx[p - 1]:idx[p]]:
            if re.sub(r"[^\w']", "", w["text"]).lower() == word:
                c += 1
                if c == n:
                    return LEAD + w["start"] - starts[p - 1] + off
        sys.exit(f"cue word '{word}' not found in paragraph {p}")

    K = {sid: [(a, wt(p, wd, n, off)) for a, p, wd, n, off in cues] for sid, cues in CUES.items()}
    segs = [[max(0.0, starts[i] - 0.06), (words[idx[i + 1] - 1]["end"] if i < 11 else final_end) + 0.10] for i in range(12)]
    json.dump({"K": K, "segs": segs, "LEAD": LEAD, "TAIL": TAIL}, open("timing.json", "w"), indent=1)
    print("timing.json written")


def warp_fn(K, sid):
    pts = [(0.0, 0.0)]
    for a, r in sorted(K.get(sid, []), key=lambda x: x[1]):
        if r > pts[-1][0] and a > pts[-1][1]:
            pts.append((r, a))
    R, A = [p[0] for p in pts], [p[1] for p in pts]

    def f(r):
        if r >= R[-1]:
            return A[-1] + (r - R[-1])
        i = bisect.bisect_right(R, r) - 1
        return A[i] + (A[i + 1] - A[i]) * (r - R[i]) / (R[i + 1] - R[i])

    def inv(a):
        if a >= A[-1]:
            return R[-1] + (a - A[-1])
        i = bisect.bisect_right(A, a) - 1
        return R[i] + (R[i + 1] - R[i]) * (a - A[i]) / (A[i + 1] - A[i])
    return f, inv


def step_film():
    from playwright.sync_api import sync_playwright
    T = json.load(open("timing.json"))
    os.makedirs("parts", exist_ok=True)
    plan = []
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=chrome, args=["--no-sandbox"]) if chrome else p.chromium.launch()
        pg = b.new_page(viewport={"width": 1920, "height": 1080})
        pg.goto("file://" + os.path.join(HERE, "scenes.html"))
        pg.wait_for_timeout(600)
        for k, sid in enumerate(IDS):
            f, inv = warp_fn(T["K"], sid)
            rend = inv(pg.evaluate(f"animEnd('{sid}')")) + 0.3
            seglen = T["segs"][k][1] - T["segs"][k][0]
            dur = round(max(LEAD + seglen + TAIL, rend + 0.8, 5.0), 2)
            n = math.ceil(min(rend, dur) * FPS)
            hold = dur - n / FPS
            tmp = f"parts/{sid}.tmp.mp4"
            vf = (f"tpad=stop_mode=clone:stop_duration={hold:.3f},fade=t=in:st=0:d=0.4,"
                  f"fade=t=out:st={dur - 0.45:.3f}:d=0.45,format=yuv420p")
            ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-i", "-",
                                   "-vf", vf, "-t", str(dur), "-c:v", "libx264", "-crf", "20", "-preset", "veryfast",
                                   "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
            t0 = time.time()
            for i in range(n):
                pg.evaluate(f"renderAt('{sid}',{f(i / FPS):.4f})")
                ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
            ff.stdin.close()
            if ff.wait() == 0:
                os.replace(tmp, f"parts/{sid}.mp4")
            plan.append({"id": sid, "dur": dur})
            print(f"{sid}: {dur}s, {n} frames, {time.time() - t0:.0f}s", flush=True)
        b.close()
    json.dump(plan, open("plan.json", "w"))


def step_audio():
    import numpy as np
    T = json.load(open("timing.json"))
    plan = json.load(open("plan.json"))
    sr = 48000
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "narration.mp3", "-ar", str(sr), "-ac", "2", "narr48.wav"], check=True)
    with wave.open("narr48.wav") as w:
        x = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").reshape(-1, 2).astype(np.float32) / 32768
    total = sum(p["dur"] for p in plan)
    N = int(round(total * sr))
    voice = np.zeros((N, 2), np.float32)
    active = np.zeros(N, bool)
    t = 0.0
    for p, (a, b) in zip(plan, T["segs"]):
        s = x[int(a * sr):int(b * sr)].copy()
        fl = int(0.02 * sr)
        s[:fl] *= np.linspace(0, 1, fl)[:, None]
        s[-fl:] *= np.linspace(1, 0, fl)[:, None]
        o = int((t + LEAD) * sr)
        voice[o:o + len(s)] += s
        active[o:o + len(s)] = True
        t += p["dur"]
    tt = np.arange(N) / sr
    chords = [[220.0, 261.63, 329.63, 392.0], [174.61, 220.0, 261.63, 329.63], [130.81, 196.0, 261.63, 329.63], [196.0, 246.94, 293.66, 392.0]]
    pad = np.zeros((N, 2), np.float32)
    for k in range(int(math.ceil(total / 8.0)) + 1):
        c = chords[k % 4]
        st, en = k * 8.0 - 1.5, k * 8.0 + 9.5
        m = (tt >= st) & (tt < en)
        if not m.any():
            continue
        q = tt[m] - st
        env = np.minimum(1, q / 2.5) * np.minimum(1, (en - st - q) / 2.5)
        for j, fq in enumerate(c):
            for side, det in ((0, -0.6), (1, 0.6)):
                pad[m, side] += (np.sin(2 * np.pi * (fq + det) * tt[m] + j) + 0.18 * np.sin(4 * np.pi * (fq + det) * tt[m])) * env
    pad /= np.abs(pad).max()
    g = np.where(active, 10 ** (-31 / 20), 10 ** (-25 / 20)).astype(np.float32)
    g = np.convolve(g, np.ones(int(0.25 * sr)) / int(0.25 * sr), mode="same")
    fade = np.minimum(1, np.minimum(tt / 2.0, (total - tt) / 3.0))
    mix = voice + pad * (g * fade)[:, None]
    with wave.open("mix.wav", "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(mix, -1, 1) * 32767).astype("<i2").tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "mix.wav", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", str(sr), "mix_norm.wav"], check=True)
    print(f"mix_norm.wav: {total:.1f}s")


def step_mux():
    with open("list.txt", "w") as f:
        f.writelines(f"file 'parts/{sid}.mp4'\n" for sid in IDS)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "list.txt", "-c", "copy", "silent.mp4"], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "silent.mp4", "-i", "mix_norm.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", "out.tmp.mp4"], check=True)
    os.replace("out.tmp.mp4", "tpm-playbook-overview.mp4")
    print("wrote tpm-playbook-overview.mp4")


if __name__ == "__main__":
    steps = sys.argv[1:] or ["timing", "film", "audio", "mux"]
    for s in steps:
        {"timing": step_timing, "film": step_film, "audio": step_audio, "mux": step_mux}[s]()
