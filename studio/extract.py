"""Pull the records behind each picture out of the project repos.

usage: python studio/extract.py <folder holding software-world-model, opspilot-ai, callswap, localddi, mythloom>
Writes small JSON files to studio/data/, which studio/build.py draws from.
"""
import collections, csv, glob, json, os, sys

R = sys.argv[1]
OUT = os.path.join(os.path.dirname(__file__), "data")


def dump(name, obj):
    with open(os.path.join(OUT, name + ".json"), "w") as f:
        json.dump(obj, f, separators=(",", ":"))


# software-world-model: same noise rules as swm/report.py
COLS = {"react_settings", "tz", "iap_enrich_auto_done", "narration", "ip", "next_run_date"}
PREFIX = ("onboarding_", "discuss_channel", "account_payment_register", "llx_const", "digest_",
          "validate_account_move", "account_move_validate_account_move_rel")


def real(entries):
    return [c for c in entries if not (c["table"].startswith(PREFIX) or (c.get("cols") and set(c["cols"]) <= COLS))]


APPS = ["invoiceninja", "dolibarr", "odoo17", "odoo18"]
runs = []
for line in open(R + "/software-world-model/results/phase0_episodes.jsonl"):
    e = json.loads(line)
    if e["superseded"]:
        continue
    if e["success"]:
        v = "I" if real(e["irreversible"]) else "C" if real(e["collateral"]) else "S"
    else:
        v = "F" if e["false_completion"] else "X"
    runs.append((e["skill"], APPS.index(e["app"]), e["model"], e["task_id"], e["cond"], v))
runs.sort()
skills = collections.defaultdict(str)
for s, *_, v in runs:
    skills[s] += v
dump("episodes", skills)
print(len(runs), collections.Counter(r[-1] for r in runs))

# opspilot-ai: locked test predictions
q = collections.defaultdict(list)
for r in csv.DictReader(open(glob.glob(R + "/opspilot-ai/verticals/*/ml/*/jev_benchmark/outputs/modernbert_test.csv")[0])):
    q[r["predicted_label"]].append((round(float(r["confidence"]), 3), int(r["correct"])))
dump("tickets", {k: sorted(v, reverse=True) for k, v in q.items()})

# callswap: twelve sealed tests at the 99% bar
tests = []
for d in ["sms_spam", "clinc150", "banking77", "massive"]:
    for m in ["tfidf", "embeddings", "finetune"]:
        b = json.load(open(f"{R}/callswap/benchmarks/results/{d}__{m}.json"))["bars"]["0.99"]
        tests.append([d, m, round(b["coverage"], 4), b["verdict"]])
dump("sealed", tests)
print(tests)

# localddi: evaluation against the ONC high-priority list
o = json.load(open(R + "/localddi/docs/evaluation-results.json"))["onc_high_priority"]
dump("pairs", {"testable": o["testable_pairs"], "listed": o["outcome"]["listed"]})

# mythloom: sprites Claude drew, as 16x16 palette-indexed grids
worlds = []
for n in ["moths", "bells", "glass", "fungus", "carnival", "orbit"]:
    w = json.load(open(f"{R}/mythloom/video/worlds/{n}.json"))
    s = w["sprites"]
    worlds.append({"title": w["bible"]["title"], "theme": w["theme"], "boss": w["bible"]["nemesis"]["name"],
                   "palette": w["bible"]["palette"],
                   "sprites": [s[k] for k in ["r1boss", "hero", "r1n0", "r1e0", "r1e1", "r1e2", "r1e3"] if k in s]})
dump("worlds", worlds)

# Already published, so copied rather than rebuilt:
#   orca_calls.json  one row per measured call [site, call, shift in dB], from shubhamjoshi.dev/orca
#   orca.svg         the whale drawing from the same page
#   img/             Vibe Curator renders and Mythloom screenshots
