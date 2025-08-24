# retrieve.py
import requests

def retrieve_articles(query, num_results=5):
    """
    Simulate retrieving articles for a given query.
    Returns a list of dictionaries with 'source' and 'url'.
    
    In a real project, you could integrate with:
    - Google News API
    - Bing News API
    - Custom web scraping
    """
    try:
        # Dummy example: Replace with actual API call or scraping
        articles = [
            {"source": "BBC", "url": f"https://www.bbc.com/search?q={query.replace(' ', '+')}"},
            {"source": "CNN", "url": f"https://edition.cnn.com/search?q={query.replace(' ', '+')}"},
        ]
        return articles[:num_results]
    except Exception as e:
        print(f"Error retrieving articles: {e}")
        return []

# Example usage (for testing)
if __name__ == "__main__":
    query = "Bill Gates"
    results = retrieve_articles(query)
    for r in results:
        print(r)
