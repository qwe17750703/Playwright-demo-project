import json
import time
import pytest
from playwright.sync_api import Playwright, expect

# pytest --browser_name chrome --tracing on --html

from pageObjects.dashboard import DashboardPage
from utils.apiBaseFramework import APIUtils

from pageObjects.login import LoginPage


# json file -> util- access into test
with open("data/credentials.json", "r") as f:
    test_data = json.load(f)
    print(test_data)
    user_credential_list = test_data['user_credentials']

# 這裡練習的是把測試資料寫在另外一個檔案
# 好處是讓code 可以針對不同的測試資料都能跑，而不用一直改code

@pytest.mark.smoke
@pytest.mark.parametrize('user_credentials',user_credential_list) # user_credential_list 是source 用拿來用的資料(因為這資料室json需要被打開且閱讀)
                                                                  # user_credentials 在這是個tag 用來給下面程式碼來使用
def test_e2e_web_api(playwright: Playwright, browser_instance, user_credentials): # 這裡的user_credentials 是來自於conftest的檔案 @pytest.fixture
    # browser = playwright.chromium.launch(headless=False)
    # context = browser.new_context()
    # page = context.new_page()
    # 這三段每次都要創立browser 的code 放到 conftest.py
    username = user_credentials["userEmail"]
    password =  user_credentials["password"]

    #create order -> orderId
    api_utils = APIUtils()
    order_id = api_utils.createOrder(playwright, user_credentials)

    #login (POM (Page object mode way)
    login_page = LoginPage(browser_instance)  # object for LoginPage class
    login_page.navigate()
    dashboard_page = login_page.login(username,password)



    #login
    # page.goto("https://rahulshettyacademy.com/client")
    # page.get_by_placeholder("email@example.com").fill( user_credentials["userEmail"])  # 目的是用在這裡
    # page.get_by_placeholder("enter your passsword").fill(user_credentials["password"])
    # page.get_by_role("button", name="login").click()

    # # orders History page -> order is present
    # page.get_by_role("button", name="ORDERS").click()
    # # 跳到歷史紀錄那，來檢查Order ID在不在

    # POM way
    # dash_board_page = DashboardPage(page)
    # 另外種方式可以直接在 login method裡面 return DashboardPage object
    # 就不用每次都要宣告創造 object了
    order_history_page = dashboard_page.select_orders_nav_link()  # 有return object
    order_detail_page = order_history_page.select_order(order_id) # 有return object
    order_detail_page.verify_order_message()

    # row = page.locator("tr").filter(has_text=order_id)
    # # 回傳符合我創造的訂單ID 的那行紀錄
    # row.get_by_role("button", name="View").click()
    # 上面三行code被放到 order_history


    # expect(page.locator(".tagline")).to_contain_text("Thank you for Shopping With Us")
    # 上面那段被放到 order_detail