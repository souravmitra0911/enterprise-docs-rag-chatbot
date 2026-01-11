import time
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
from urllib.parse import urlparse, urljoin

MAX_DEPTH = 1
MAX_PAGES = 5
ALLOWED_PATHS = ["/solutions", "/articles", "/documentation"]

def is_allowed_link(url, base_domain):
    parsed = urlparse(url)

    if parsed.netloc and parsed.netloc != base_domain:
        return False

    return any(path in parsed.path for path in ALLOWED_PATHS)

def extract_links(html, base_url, base_domain):
    soup = BeautifulSoup(html, "html.parser")
    links = set()

    for a in soup.find_all("a", href=True):
        full_url = urljoin(base_url, a["href"])
        if is_allowed_link(full_url, base_domain):
            links.add(full_url)

    return list(links)

def crawl_authenticated_site(start_url):
    visited = set()
    to_visit = [(start_url, 0)]
    collected_text = []

    base_domain = urlparse(start_url).netloc

    with sync_playwright() as p:
        # Headful browser (less bot detection)
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        print("\n🔐 Browser opened. Please log in manually.")
        page.goto(start_url)

        print("⏳ You have 60 seconds to complete login...")
        time.sleep(60)

        print("✅ Starting crawl...\n")

        while to_visit and len(visited) < MAX_PAGES:
            url, depth = to_visit.pop(0)

            if url in visited or depth > MAX_DEPTH:
                continue

            print(f"[Crawling] {url}")
            page.goto(url)

            # ❗ DO NOT wait for networkidle (SPAs never reach it)
            time.sleep(5)

            html = page.content()
            soup = BeautifulSoup(html, "html.parser")
            text = soup.get_text(separator="\n")

            collected_text.append(text)
            visited.add(url)

            if depth < MAX_DEPTH:
                for link in extract_links(html, url, base_domain):
                    if link not in visited:
                        to_visit.append((link, depth + 1))

        browser.close()

    return "\n".join(collected_text)
