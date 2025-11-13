from playwright.sync_api import Page, expect
from utils.data_reader import get_locator

class AddToKart:
    def __init__(self, page:Page):
        self.page=page
        self.all_products=get_locator("allProductName")
        self.addToCartBtn=get_locator("addToCartButton")
        self.products=[]
        
    def navigate_to_app(self):
        self.page.goto("https://rahulshettyacademy.com/seleniumPractise/#/", wait_until="domcontentloaded")

    def get_all_products(self):
        product_list = self.page.locator(self.all_products)
        product_list.first.wait_for(state="visible", timeout=5000)
        product_count = product_list.count()
        print(f"🟢 No. of products found: {product_count}")

        for i in range(product_count):
            product_name = product_list.nth(i).inner_text().strip()
            self.products.append(product_name)
            print(f"➡️ Product {i+1}: {product_name}")

        return self.products

    def add_all_products_to_cart(self):
        # Ensure we already have product names
        if not self.products:
            self.get_all_products()

        product_list = self.page.locator(self.all_products)
        add_buttons = self.page.locator(self.addToCartBtn)

        product_count = product_list.count()
        print(f"🛒 Adding {product_count} products to cart...")

        for i in range(product_count):
            add_buttons.nth(i).click()
            print(f"✅ Added to cart: {self.products[i]}")

        # Validation after adding
        cart_text = self.page.locator(self.cart_info).inner_text().strip()
        print(f"🧾 Cart Info: {cart_text}")

        # Validate that cart items increased
        if "Items" in cart_text:
            cart_count = int(cart_text.split("=")[1].strip())
            expect(cart_count).to_be_greater_than(0)
            print(f"🎉 Validation Passed: Cart count is {cart_count}")
        else:
            print("❌ Cart info not found or not updated!")

        return self.products