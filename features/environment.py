from playwright.sync_api import sync_playwright

def before_all(context):
        context.playwright = sync_playwright().start()
        context.browser = context.playwright.chromium.launch(headless=False)
        context.context=context.browser.new_context()
        context.page=context.context.new_page()
        context.page.set_viewport_size({"width":1920, "height": 1080})
   
def after_all(context):
        context.context.close()
        context.browser.close()
        context.playwright.stop() 
        print("Browser closed successfully")
 