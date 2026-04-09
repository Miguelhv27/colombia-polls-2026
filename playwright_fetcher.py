# playwright_fetcher.py
import sys
import asyncio
from playwright.sync_api import sync_playwright

def fetch(url, wait_seconds=4):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
            locale="es-CO",
            viewport={"width": 1280, "height": 800},
        )
        page = context.new_page()
        page.goto(url, timeout=30000)
        page.wait_for_timeout(wait_seconds * 1000)
        html = page.content()
        browser.close()
        return html

if __name__ == "__main__":
    url = sys.argv[1]
    wait = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    print(fetch(url, wait))