from playwright.sync_api import Page
import pytest
fakePayloadOrderResponse = {"data":[],"message":"No Orders"}

def intercept_response(route):
    route.fulfill(
            json = fakePayloadOrderResponse
    )

@pytest.mark.smoke
def test_Network_1(page: Page):
    page.goto("https://rahulshettyacademy.com/client")
    # 監聽這個Listener Call
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-for-customer/*", intercept_response)
    # * 代表全部  > 通常是 Customer ID
    # 當這個url 被觸發的時候，執行後面的event
    page.get_by_placeholder("email@example.com").fill("anshika@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Iamking@000")
    page.get_by_role("button", name="login").click()
    page.get_by_role("button", name="ORDERS").click()
    order_text  = page.locator(".mt-4").text_content()
    print(order_text)
    # 搜尋這個class name "mt-4" 的字串 要用 .