# Edit evalset.json: [{"q": "...", "keywords": ["word1", "word2"]}, ...]
import json
from rag import answer

tests = json.load(open("evalset.json"))
hits = 0
for t in tests:
    a, _ = answer(t["q"])
    ok = all(k.lower() in a.lower() for k in t["keywords"])
    hits += ok
    print("PASS" if ok else "FAIL", "-", t["q"])
print(f"Accuracy: {hits}/{len(tests)} = {hits/len(tests):.0%}")
