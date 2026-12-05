from search_tool import search_web

results = search_web("cyclone Arnab")

for number, r in enumerate(results, start=1):
    print(f"--- Result {number} ---")
    print("Title:", r["title"])
    print("URL:", r["url"])
    print("Snippet:", r["content"][:300])
    print()