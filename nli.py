# nli.py
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch

# Load NLI model (e.g., roberta-large-mnli)
MODEL_NAME = "roberta-large-mnli"
_tok = AutoTokenizer.from_pretrained(MODEL_NAME)
_model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME)

LABELS = ["entailment", "neutral", "contradiction"]

def nli_prob(premise, hypothesis):
    """
    Returns the probability scores for entailment, neutral, contradiction
    between premise and hypothesis.
    """
    inputs = _tok(premise, hypothesis, return_tensors="pt", truncation=True, padding=True, max_length=256)

    with torch.no_grad():
        logits = _model(**inputs).logits
        probs = torch.softmax(logits, dim=1)

    # Return probabilities as tuple (contradiction, neutral, entailment)
    c = probs[0, 2].item()  # entailment index
    n = probs[0, 1].item()  # neutral index
    e = probs[0, 0].item()  # contradiction index

    # Correct mapping: LABELS = ["entailment", "neutral", "contradiction"]
    return e, n, c  # contradiction, neutral, entailment

# Wrapper to keep backward compatibility for existing code
def check_nli(premise, hypothesis):
    e, n, c = nli_prob(premise, hypothesis)
    # Determine label with highest probability
    max_prob = max(e, n, c)
    if max_prob == e:
        label = "entailment"
    elif max_prob == c:
        label = "contradiction"
    else:
        label = "neutral"
    return {"label": label, "confidence": round(max_prob, 3)}

# Example usage
if __name__ == "__main__":
    premise = "Bill Gates is a philanthropist."
    hypothesis = "Bill Gates donates to charity."
    result = check_nli(premise, hypothesis)
    print(result)
