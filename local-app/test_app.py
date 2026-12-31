from app import plan
assert plan([{"asset":"A","severity":"high"}])["status"] == "awaiting human approval"
assert plan([], True)["tasks"] == []
