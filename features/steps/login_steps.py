from behave import Given, given, when, then
from playwright.sync_api import sync_playwright
from pages.LoginPage import LoginPage
from features import environment


@Given("I launch the application")
def step_open_browser(context):
    context.login_steps= LoginPage(context.page)
    context.login_steps.navigate()

@when("enter valid username and password")
def step_enter_credentials(context):
    #test_data = get_test_data("valid_user")
    email="shrutikatageri184@gmail.com"
    context.login_steps.enter_credentials(email)
    


@when("I click on the login button")
def step_click_Login(context):
   context.login_steps.click_loginBtn()


#@then(u'I should see the homepage')
#def step_impl(context):
    
   