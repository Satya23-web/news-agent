import trafilatura


def read_page(url, max_chars=4000):
    try:
        downloaded = trafilatura.fetch_url(url)
        if downloaded is None:
            return None

        text = trafilatura.extract(
            downloaded,
            include_comments=False,
            include_tables=False,
        )
        if not text:
            return None

        return text[:max_chars]
    except Exception as error:
        print(f"Could not read {url}: {error}")
        return None