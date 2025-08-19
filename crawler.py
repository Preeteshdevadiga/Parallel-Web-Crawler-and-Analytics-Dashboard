import requests
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor

def fetch_url(url):
    """
    Fetch a single URL and extract title, meta description, and text length.
    """
    try:
        r = requests.get(url, timeout=5)
        soup = BeautifulSoup(r.text, 'html.parser')
        title = soup.title.string if soup.title else 'No title'
        meta = soup.find('meta', attrs={'name':'description'})
        meta_desc = meta['content'] if meta else 'No meta'
        text_length = len(soup.get_text())
        return {'url': url, 'title': title, 'meta': meta_desc, 'length': text_length}
    except Exception as e:
        return {'url': url, 'title': 'Error', 'meta': str(e), 'length': 0}

def parallel_crawl(urls, max_workers=5):
    """
    Crawl a list of URLs in parallel using ThreadPoolExecutor.
    """
    results = []
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = [executor.submit(fetch_url, url) for url in urls]
        for f in futures:
            results.append(f.result())
    return results
