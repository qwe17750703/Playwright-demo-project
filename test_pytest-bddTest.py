import pytest
from pytest_bdd import given, when, then, parsers, scenarios

from pageObjects.login import LoginPage
from utils.apiBaseFramework import APIUtils

# 會先檢查scenarios檔案在哪?
scenarios('features/orderTransaction.feature')

@pytest.fixture
def share_data():
    return {}

#parsers.parse 是要讓你把後面的字串的{參數}可以拿出來給下面的方法用
@given(parsers.parse('place the item order with {username} and {password}'))
# 資料可以從bdd 那裡的參數拿到，並不需要從json file 這裡拿 user_credentials
# 並且這參數是要用 {} 來表示你要使用。
def place_item_order(playwright, username, password, share_data):
    user_credentials = {}
    user_credentials["userEmail"] = username
    user_credentials["password"] = password
    # 上面這三段這樣寫，是不想要影響在framework_web_api 這裡原本的方法是要帶入dict 參數的。
    # 而這個dict 原本是在json file裡，但我們這裡已經有 feature file 的 username & password了。
    api_utils = APIUtils()
    order_id = api_utils.createOrder(playwright, user_credentials)
    share_data["order_id"] = order_id

# 在feature裡Given到When之間的區塊都算 Given
@given('the user is on landing page')
def user_on_landing_page(browser_instance, share_data):  #browser_instance from conftest file
    login_page = LoginPage(browser_instance)
    login_page.navigate()
    share_data['login_page'] = login_page
    # 為了把login_page這個object傳到下方method
    # 上面創造了一個fixture，來把參數傳下去
    # share_data會在method開始前被執行，先傳一個空dict


@when(parsers.parse('I login to portal with {username} and {password}'))
def login_to_portal(username, password, share_data):
    login_page = share_data['login_page']
    dashboard_page = login_page.login(username, password)
    share_data['dashboard_page'] = dashboard_page


@when('navigate to orders page')
def navigate_to_orders_page(share_data):
    dashboard_page = share_data['dashboard_page']
    order_history_page = dashboard_page.select_orders_nav_link()
    share_data['order_history_page'] = order_history_page

@when('select the orderId')
def select_order_id(share_data):
    order_history_page = share_data['order_history_page']
    order_id = share_data["order_id"]
    order_detail_page = order_history_page.select_order(order_id)
    share_data["order_detail_page"] = order_detail_page

@then('order message is successfully displayed')  #記得 '' 裡面內容不能包含 AND WHEN GIVEN then 這種關鍵字
def order_message_successfully_displayed(share_data):
    order_detail_page = share_data['order_detail_page']
    order_detail_page.verify_order_message()