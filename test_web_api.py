import time

from playwright.sync_api import Playwright, expect

from utils.apiBase import APIUtils


def test_e2e_web_api(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    #create order -> orderId
    api_utils = APIUtils()
    order_id = api_utils.createOrder(playwright)

    #login
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_placeholder("email@example.com").fill("anshika@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Iamking@000")
    page.get_by_role("button", name="login").click()


    #orders History page -> order is present
    page.get_by_role("button", name="ORDERS").click()
    # 跳到歷史紀錄那，來檢查Order ID在不在

    row = page.locator("tr").filter(has_text=order_id)
    # 回傳符合我創造的訂單ID 的那行紀錄
    row.get_by_role("button", name="View").click()
    expect(page.locator(".tagline")).to_contain_text("Thank you for Shopping With Us")
    time.sleep(1)
    context.close()