"""Download Youdao recordings (UK + US) for every word into the APK assets.
Files: app/src/main/assets/audio/{uk,us}/<index>.mp3  (index = position in words.js)."""
import json, os, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "app", "src", "main", "assets")
src = open(os.path.join(ASSETS, "words.js"), encoding="utf-8").read()
words = json.loads(src[src.index("["):src.rindex("]") + 1])
TYPES = {"uk": 1, "us": 2}

def is_mp3(b):
    return len(b) > 800 and (b[:3] == b"ID3" or (b[0] == 0xFF and (b[1] & 0xE0) == 0xE0))

def job(args):
    acc, i, w = args
    path = os.path.join(ASSETS, "audio", acc, f"{i}.mp3")
    if os.path.exists(path) and os.path.getsize(path) > 800:
        return "cached"
    url = "https://dict.youdao.com/dictvoice?audio=" + urllib.parse.quote(w) + f"&type={TYPES[acc]}"
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            data = urllib.request.urlopen(req, timeout=20).read()
            if is_mp3(data):
                with open(path, "wb") as f:
                    f.write(data)
                return "ok"
            return "bad"
        except Exception:
            time.sleep(1.5 * (attempt + 1))
    return "fail"

for acc in TYPES:
    os.makedirs(os.path.join(ASSETS, "audio", acc), exist_ok=True)
jobs = [(acc, i, w[0]) for acc in TYPES for i, w in enumerate(words)]
stats = {}
with ThreadPoolExecutor(12) as ex:
    for n, r in enumerate(ex.map(job, jobs), 1):
        stats[r] = stats.get(r, 0) + 1
        if n % 1000 == 0:
            print(n, "/", len(jobs), stats, flush=True)
print("done", stats)
missing = stats.get("bad", 0) + stats.get("fail", 0)
# Fail the build only if most downloads failed (e.g. the site blocked the runner).
if missing > len(jobs) * 0.5:
    sys.exit("too many missing recordings: %d" % missing)
