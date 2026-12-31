import argparse
import json

def plan(observations, approved=False):
    allowed = {"low", "medium", "high"}
    if any(o.get("severity") not in allowed for o in observations):
        raise ValueError("Invalid severity")
    tasks = [{"asset": o["asset"], "severity": o["severity"],
              "action": "Request qualified inspection"} for o in observations
             if o["severity"] in {"medium","high"}]
    tasks.sort(key=lambda x: x["severity"] != "high")
    return {"tasks": tasks, "status": "approved for review" if approved else "awaiting human approval"}

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("observations", help="JSON file")
    p.add_argument("--approve-review", action="store_true")
    a=p.parse_args()
    with open(a.observations, encoding="utf-8") as f:
        print(json.dumps(plan(json.load(f), a.approve_review), indent=2))
