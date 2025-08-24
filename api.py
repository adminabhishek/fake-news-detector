# api.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

# Import your project modules
from retrieve import retrieve_articles
from scrape import scrape_articles
from rank import rank_articles
import re
from nli import check_nli
from verdict import get_verdict

app = FastAPI(
    title="Fake News Detector API",
    description="API to detect fake news and provide evidence & sources",
    version="1.0.0"
)

# Allow CORS so Streamlit can call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# Request model
class NewsRequest(BaseModel):
    text: str

# Response model
class Evidence(BaseModel):
    source: str
    snippet: str
    url: str


# Updated response model for frontend compatibility
class NewsResponse(BaseModel):
    label: str
    rationale: str
    evidence: list

@app.post("/check", response_model=NewsResponse)
def check_news(request: NewsRequest):
    try:
        text = request.text.strip()
        if not text:
            raise HTTPException(status_code=400, detail="Text is required")

        # Step 1: Retrieve articles
        articles = retrieve_articles(text)

        # Step 2: Scrape content (optional, if needed)
        scraped_articles = scrape_articles(articles)
        # Filter out articles without content
        scraped_articles = [a for a in scraped_articles if a.get('content')]
        if not scraped_articles:
            raise HTTPException(status_code=404, detail="No article content could be retrieved from sources.")


        # Step 3: Rank articles by relevance
        ranked_articles = rank_articles(text, scraped_articles)

        # Step 4: Extract evidence sentences and build evidence items
        SPLIT_RE = re.compile(r'(?<!\w\.\w.)(?<![A-Z][a-z]\.)(?<=\.|\?)\s')
        evidence_items = []
        for article in ranked_articles:
            content = article.get('content', '')
            url = article.get('url', '')
            source = article.get('source', 'Unknown')
            domain = re.sub(r'^https?://(www\.)?', '', url).split('/')[0] if url else ''
            # Split content into sentences
            sentences = [s.strip() for s in SPLIT_RE.split(content) if s.strip()]
            for sent in sentences:
                # Optionally, you could add similarity scoring here
                evidence_items.append({
                    "sentence": sent,
                    "url": url,
                    "domain": domain,
                    "similarity": 1.0  # Dummy similarity, replace with real if available
                })

        if not evidence_items:
            raise HTTPException(status_code=404, detail="No evidence sentences could be extracted from articles.")

        # Step 5: Get final verdict
        verdict = get_verdict(text, evidence_items)

        # Format evidence for frontend (list of dicts with sentence, url, domain, nli)
        evidence_out = []
        for ev in verdict.get('evidence', [])[:3]:
            evidence_out.append({
                'sentence': ev.get('sentence', ''),
                'url': ev.get('url', ''),
                'domain': ev.get('domain', ''),
                'nli': ev.get('nli', {})
            })

        return NewsResponse(
            label=verdict.get('label', 'UNCLEAR'),
            rationale=verdict.get('rationale', ''),
            evidence=evidence_out
        )

    except HTTPException as he:
        raise he
    except Exception as e:
        # Log the error for debugging
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


if __name__ == "__main__":
    # Run FastAPI server
    uvicorn.run(app, host="127.0.0.1", port=8000)
