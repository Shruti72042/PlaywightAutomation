from playwright.sync_api import sync_playwright

def run_playwright_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://example.com")
        print("Title of the page:", page.title())
        page.screenshot(path="example_page.png")
        browser.close()

if __name__ == "__main__":
    run_playwright_test()
