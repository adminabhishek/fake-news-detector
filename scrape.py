# scrape.py
import requests
from bs4 import BeautifulSoup

# List of trusted Indian and global news sources
TRUSTED_SOURCES = [
    "bbc.com",
    "cnn.com",
    "thehindu.com",
    "timesofindia.indiatimes.com",
    "indianexpress.com",
    "hindustantimes.com",
    "ndtv.com",
    "news18.com"
]

def scrape_articles(articles):
    """
    Given a list of articles with 'url' and 'source',
    scrape the content from each URL and return a list of articles with 'content'.
    """
    scraped_articles = []
    
    for article in articles:
        url = article.get("url")
        if not url:
            continue
        
        # Skip URLs not in trusted sources
        if not any(src in url for src in TRUSTED_SOURCES):
            print(f"Skipping untrusted source: {url}")
            continue
        
        try:
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                              "(KHTML, like Gecko) Chrome/115.0 Safari/537.36"
            }
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, "html.parser")
            
            # Extract main text: paragraphs inside article tags or just all <p>
            article_tag = soup.find("article")
            if article_tag:
                paragraphs = article_tag.find_all("p")
            else:
                paragraphs = soup.find_all("p")
            
            content = " ".join([p.get_text() for p in paragraphs])
            
            # Skip if content is too short
            if len(content) < 100:
                continue
            
            scraped_articles.append({
                "source": article.get("source", "Unknown"),
                "url": url,
                "content": content
            })
        except Exception as e:
            print(f"Failed to scrape {url}: {e}")
    
    return scraped_articles


# Example usage
if __name__ == "__main__":
    test_articles = [
        {"source": "The Hindu", "url": "https://www.thehindu.com/news/national/bihar-sir-documents-of-over-98-electors-received-says-election-commission-of-india/article67012345.ece"},
        {"source": "Times of India", "url": "https://timesofindia.indiatimes.com/city/patna/bihar-sir-elector-documents-received-98/articleshow/100123456.cms"}
    ]
    
    scraped = scrape_articles(test_articles)
    for art in scraped:
        print(art["source"], art["content"][:300])
        