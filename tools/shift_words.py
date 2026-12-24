"""Show captions earlier: shift every not-yet-shifted word in <job>/work/words.json by -SHIFT seconds."""
import json, sys
SHIFT = 0.3
p = sys.argv[1] + "/work/words.json"
d = json.load(open(p))
n = 0
for w in d["words"]:
    if not w.get("sh"):
        w["s"] = round(max(0, w["s"] - SHIFT), 2); w["e"] = round(max(w["s"] + 0.05, w["e"] - SHIFT), 2); w["sh"] = 1; n += 1
json.dump(d, open(p, "w"))
print(f"shifted {n} words")
