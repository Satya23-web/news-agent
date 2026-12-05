import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()

client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


def search_web(query, max_results=5):
    try:
        response = client.search(
            query=query,
            topic="news",
            days=30,
            max_results=max_results,
        )
    except Exception as error:
        print(f"Search failed for '{query}': {error}")
        return []

    results = []
    for item in response["results"]:
        results.append({
            "title": item["title"],
            "url": item["url"],
            "content": item["content"],
        })
    return results