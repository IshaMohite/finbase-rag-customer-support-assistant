"""Run: python -m eval.evaluate   (add LLM_API_KEY to score answers too)"""
import json, os, re, time
from dotenv import load_dotenv
load_dotenv()
from app import rag

r = rag.Retriever()
rows = json.load(open("eval/questions.json"))
known = [x for x in rows if x["source"]]
hit = rr = precision = 0
for x in known:
    hits, _ = r.search(x["question"])
    good = [c["source"] == x["source"] for c in hits]
    hit += any(good)
    rr += 1 / (good.index(True) + 1) if any(good) else 0
    precision += sum(good) / max(len(good), 1)
n = len(known)
print(f"{rag.MODE}: chunks={len(r.chunks)} hit@5={hit/n:.2f} MRR={rr/n:.2f} doc-precision@5={precision/n:.2f}")

if os.getenv("LLM_API_KEY"):
    correct = cited = grounded = abstained = 0
    nums = lambda s: set(re.findall(r"\d+(?:\.\d+)?", s.replace(",", "")))
    for x in rows:
        out = rag.answer(r, x["question"])
        time.sleep(5)                       # stay under free-tier rate limits
        if not x["source"]:
            abstained += not out["grounded"]
            continue
        ok = all(m.lower() in out["answer"].lower() for m in x["must_include"])
        correct += ok
        cited += any(s["source"] == x["source"] for s in out["sources"])
        support = nums(" ".join(s["text"] for s in out["sources"]) + x["question"])
        grounded += out["grounded"] and nums(out["answer"]) <= support
        if not ok:
            print("CHECK:", x["question"], "->", out["answer"])
    print(f"correct={correct/n:.2f} citation={cited/n:.2f} numeric-grounded={grounded/n:.2f} "
          f"abstention={abstained/(len(rows)-n):.2f}")
