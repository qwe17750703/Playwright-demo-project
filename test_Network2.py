from playwright.sync_api import Page, Playwright, expect

from utils.apiBase import APIUtils


def interceptRequest(route):
    route.continue_(url="https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=69147e1f5008f6a9091a2b0f")
    # 這url 是從B帳號，取得的API url，拿這個來做edge case測試

def test_Network_2(page: Page):
    page.goto("https://rahulshettyacademy.com/client")
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=*", interceptRequest)
    page.get_by_placeholder("email@example.com").fill("anshika@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Iamking@000")
    page.get_by_role("button", name="login").click()
    page.get_by_role("button", name="ORDERS").click()
    page.get_by_role("button", name="View").first.click()
    # 只點擊第一個button
    message = page.locator(".blink_me").text_content()
    # 驗證是否在A帳號可以看得到B帳號的訂單訊息
    # 理論上會出現文字你沒權限看到這資料
    # Edge Case 之一
    print(message)
    # 在Terminal 檢驗是否出現  You are not authorize to view this order


def test_session_storage(playwright: Playwright):
    # 透過Token的方式直接登入，而非找到UI輸入帳號以及密碼
    # 速度會很快，透過UI的方式要花幾秒這幾微秒就可以了。
    api_utils = APIUtils()
    get_token = api_utils.getToken(playwright)
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    # script to inject token in session local storage
    page.add_init_script(f"""localStorage.setItem('token', '{get_token}')""")
    # """ """ 代表這段是用Javascript的，因為網頁是Javascript
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_role("button", name="ORDERS").click()
    expect(page.get_by_text('Your Orders')).to_be_visible()