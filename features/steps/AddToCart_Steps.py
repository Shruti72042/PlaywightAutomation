
from behave import Given, given, when, then
from playwright.sync_api import sync_playwright
from pages.AddToCartPage import AddToKart
from features import environment


@Given ("Hit the URL")
def step_launch_application(context):
    context.AddToCart_Steps=AddToKart(context.page)
    context.AddToCart_Steps.navigate_to_app()
    

@when ("Get all the product list on the page")
def step_add_all_the_products(context):
    context.AddToCart_Steps.get_all_products()
    
@then ("Add all the producta to cart")
def step_add_products_cart(context): 
    context.AddToCart_Steps.add_all_products_to_cart()