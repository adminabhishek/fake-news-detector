# verdict.py
from typing import List, Dict
from config import SUPPORT_THRESHOLD, REFUTE_THRESHOLD
from nli import nli_prob  # Use nli_prob for 3-way probability output

# evidence item format: {"sentence", "url", "domain", "similarity"}

def get_verdict(claim: str, evidence_items: List[Dict]) -> Dict:
    supports, refutes, neutrals = [], [], []


    for ev in evidence_items:
        c, n, e = nli_prob(ev["sentence"], claim)
        item = {**ev, "nli": {"contradiction": c, "neutral": n, "entailment": e}}

        if e >= SUPPORT_THRESHOLD:
            supports.append(item)
        elif c >= REFUTE_THRESHOLD:
            refutes.append(item)
        else:
            neutrals.append(item)

    # Sort by NLI confidence and similarity
    supports.sort(key=lambda x: (x["nli"]["entailment"], x.get("similarity", 0)), reverse=True)
    refutes.sort(key=lambda x: (x["nli"]["contradiction"], x.get("similarity", 0)), reverse=True)

    # Decision rules
    if refutes and (not supports or refutes[0]["nli"]["contradiction"] - (supports[0]["nli"]["entailment"] if supports else 0) > 0.08):
        label = "FAKE"
        rationale = "Top evidence contradicts the claim."
        top = refutes[:3]
    elif supports and not refutes:
        label = "REAL"
        rationale = "Multiple reputable sources support the claim."
        top = supports[:3]
    elif supports and refutes:
        label = "UNCLEAR"
        rationale = "Sources conflict; needs human review."
        top = (supports[:2] + refutes[:1])[:3]
    else:
        label = "UNCLEAR"
        rationale = "Insufficient high-quality evidence."
        top = neutrals[:3]

    return {
        "label": label,
        "rationale": rationale,
        "evidence": [
            {
                "sentence": t["sentence"],
                "url": t["url"],
                "domain": t["domain"],
                "nli": t["nli"]
            } for t in top
        ]
    }

# Example usage
if __name__ == "__main__":
    sample_claim = "Bill Gates is a philanthropist."
    sample_evidence = [
        {"sentence": "Bill Gates donates to charity.", "url": "https://example.com", "domain": "example.com", "similarity": 0.9},
        {"sentence": "Bill Gates is a tech entrepreneur.", "url": "https://example2.com", "domain": "example2.com", "similarity": 0.8}
    ]
    result = get_verdict(sample_claim, sample_evidence)
    print(result)
