import os
from src.crawler import parallel_crawl
from src.dashboard import display_dashboard
from src.utils import save_results

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))

# Sample URLs
urls = [
    "https://www.python.org/",
    "https://www.wikipedia.org/",
    "https://www.github.com/"
]

# Crawl websites in parallel
results = parallel_crawl(urls, max_workers=5)
print("Crawling completed. Results:")
for r in results:
    print(r)

# Save results
results_file = os.path.join(PROJECT_ROOT, 'data', 'results.csv')
save_results(results, results_file)
print(f"Results saved to {results_file}")

# Launch dashboard (streamlit)
# Command to run dashboard: streamlit run run.py
# Uncomment below line if running inside Streamlit
# display_dashboard(results)
