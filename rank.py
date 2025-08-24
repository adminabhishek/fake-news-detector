# rank.py
import re

# Regex to split text into sentences
SPLIT_RE = re.compile(r'(?<!\w\.\w.)(?<![A-Z][a-z]\.)(?<=\.|\?)\s')

def rank_articles(text, articles):
    """
    Rank articles based on similarity to the given text.
    Handles text as a string or a list of strings.
    """
    # If text is a list, join it into a single string
    if isinstance(text, list):
        text = " ".join(text)

    # Split text into sentences
    sents = [s.strip() for s in SPLIT_RE.split(text) if s.strip()]

    # Dummy scoring: simply attach a score equal to number of sentences
    ranked = []
    for article in articles:
        ranked.append({**article, "score": len(sents)})
    
    # Sort articles by score descending
    ranked.sort(key=lambda x: x["score"], reverse=True)
    return ranked

# Example usage
if __name__ == "__main__":
    sample_text = "Bill Gates shares tips for interviews."
    sample_articles = [
        {"source": "BBC", "url": "https://www.bbc.com"},
        {"source": "CNN", "url": "https://www.cnn.com"}
    ]
    ranked = rank_articles(sample_text, sample_articles)
    for r in ranked:
        print(r)
