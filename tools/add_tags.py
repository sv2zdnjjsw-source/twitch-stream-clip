"""Add reaction tags (*LAUGHS*, *SMILE FADES*...) as caption words.
usage: add_tags.py <job> '[[start_s, end_s, "*LAUGHS*"], ...]'   (stream seconds)"""
import json, sys
p = sys.argv[1] + "/work/words.json"; d = json.load(open(p)); tags = json.loads(sys.argv[2])
d["words"] = [w for w in d["words"] if not w.get("tag")]
for s, e, t in tags:
    d["words"].append({"w": t, "s": s, "e": e, "p": 1.0, "sh": 1, "tag": 1})
d["words"].sort(key=lambda w: w["s"]); json.dump(d, open(p, "w")); print("tags:", len(tags))
