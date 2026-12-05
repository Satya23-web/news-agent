from search_tool import search_web
from reader_tool import read_page

results = search_web("cyclone Arnab", max_results=5)

for number, r in enumerate(results, start=1):
    print(f"--- Result {number}: {r['title']} ---")
    text = read_page(r["url"])

    if text is None:
        print("Could not read full page. Snippet length:", len(r["content"]))
    else:
        print("Snippet length:", len(r["content"]))
        print("Full text length:", len(text))
        print("Preview:", text[:500])
    print()