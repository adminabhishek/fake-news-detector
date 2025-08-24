from typing import List


# Domains we trust more when available (still not absolute truth!)
PREFERRED_DOMAINS: List[str] = [
"reuters.com", "apnews.com", "bbc.com", "theguardian.com", "aljazeera.com",
"indianexpress.com", "thehindu.com", "timesofindia.indiatimes.com", "ndtv.com",
"factcheck.org", "politifact.com", "snopes.com", "boomlive.in", "altnews.in",
"fullfact.org", "wapo.st", "washingtonpost.com", "nytimes.com"
]


# Search settings
SEARCH_RESULTS = 10 # how many web results to fetch initially
RECENCY = "w" # 'd' (day), 'w' (week), 'm' (month)
MAX_PAGES_TO_SCRAPE = 6


# Embedding model (small & fast)
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
# NLI model (accurate but bigger). Alternatives in comments below.
NLI_MODEL = "roberta-large-mnli"


# If RAM is tight, try:
# EMBED_MODEL = "sentence-transformers/all-MiniLM-L12-v2"
# NLI_MODEL = "microsoft/deberta-v3-base-mnli" # also strong


TOP_SENTENCES_PER_DOC = 5 # evidence candidates from each document
TOTAL_EVIDENCE_CAP = 12 # global cap after merging all docs
SUPPORT_THRESHOLD = 0.55 # entailment prob to consider as support
REFUTE_THRESHOLD = 0.55 # contradiction prob to consider as refute