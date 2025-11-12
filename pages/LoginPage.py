from playwright.sync_api import Page, expect
from utils.data_reader import get_locator
#from features.steps import login_steps

import features.environment
class LoginPage():
    def __init__(self, page:Page):
        self.page=page
        #self.username_field = "input[name='username']"
        self.SignInBtn=get_locator("signIn_Btn")
        self.enter_email=get_locator("email_field")
        self.loginBtn= get_locator("login_button")
        
    def navigate(self):
        self.page.goto("https://courses.rahulshettyacademy.com", wait_until="domcontentloaded") 
    
           

    def enter_credentials(self, email):
        print("👉 Clicking on Sign In button...")
        self.page.locator(self.SignInBtn).wait_for(state="visible", timeout=10000)
        self.page.locator(self.SignInBtn).click()
    
        #self.page.get_by_text(self.SignInBtn).click()
        #self.page.click(self.click_SignInBtn)
        
        
        # Wait for the login form to load
        self.page.wait_for_load_state("networkidle")
        print(f"👉 Entering email: {email}")
        self.page.locator(self.enter_email).wait_for(state="visible", timeout=10000)
        #self.page.get_by_test_id(self.enter_email).fill(email)
        self.page.locator(self.enter_email).fill(email)
        
        print("✅ Sign In form loaded successfully")

      
        
    def click_loginBtn(self):
        self.page.locator(self.loginBtn).wait_for(state="visible", timeout=5000)
        self.page.locator(self.loginBtn).click()
        print("Successful Login")
        
       