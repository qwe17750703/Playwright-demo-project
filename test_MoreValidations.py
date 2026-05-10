import time

from playwright.sync_api import Page, expect, Playwright


def test_UICheck(page:Page):

    #hide/display and placeholder
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
    page.get_by_role("button", name= "Hide").click()
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_hidden()

    #Alertbox
    page.on("dialog", lambda dialog: dialog.accept())
    # page.on 是一個Listener 用來監視，假設發生做甚麼
    # 實際上是下面那行button來觸發這個 dialog
    # 當彈跳視窗出來的時候
    # 後面是接function 使用lambda: 匿名function 只會用一次
    # dialog.accept() 用來確認彈出的視窗
    page.get_by_role("button", name= "Confirm").click()
    time.sleep(2)

    #Framehandling
    # 如果你使用CSS locator 他會找parent的html body 而非找這個 embedded frame的
    pageFrame = page.frame_locator("#courses-iframe")
    pageFrame.get_by_role("link", name= "All Access plan").click( )
    expect(pageFrame.locator("body")).to_contain_text("Happy Subscibers")
    # CSS body的標籤裡面是否有 這段字
    # expect(pageFrame.get_by_text("Happy Subscibers")).to_be_visible()
    # 也可這樣寫

def test_DynamicTable(page: Page):

    # Check the price of rice is equal is 27
    # identify the price column
    # identify rice row
    # extract the price of rice
    # 這個表格是會dynamic的

    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    price_col_value = -1
    for index in range(page.locator("th").count()):
        # 告訴你總共有多少欄，可能這個table每次都在變動，今天3明天10
        if page.locator("th").nth(index).filter(has_text="Price").count()>0:
            price_col_value = index
            break
    print(f"price column value is {price_col_value}")

    rice_row = page.locator("tr").filter(has_text="Rice")
    expect(rice_row.locator("td").nth(price_col_value)).to_have_text("37")
    # to_have_value(): 是用來檢查 <input>, <textarea>, <select> 這些表單元素的 value 屬性。
    # to_have_text(): 才是用來檢查 <td>, <span>, <div> 這些標籤內顯示的「文字內容」。

def test_HoverMouse(page: Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    page.locator("#mousehover").hover()
    time.sleep(2)
    page.get_by_role("link", name= "Top").click()



# 執行錄製 playwright codegen %url 在cli
# 還是要根據情況再詳細修改裡面
def test_run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/client/#/auth/login")
    page.get_by_role("textbox", name="email@example.com").click()
    page.get_by_role("textbox", name="email@example.com").fill("anshika@gmail.com")
    page.get_by_role("textbox", name="email@example.com").press("Tab")
    page.get_by_role("textbox", name="enter your passsword").fill("Iamking@000")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("button", name=" Add To Cart").nth(1).click()
    page.get_by_role("alert", name="Product Added To Cart").click()
    page.get_by_role("button", name="   Cart").click()
    page.get_by_role("button", name="Checkout❯").click()
    page.get_by_role("textbox", name="Select Country").click()
    page.get_by_role("textbox", name="Select Country").fill("taiwan")
    page.get_by_text("Place Order").click()

    # ---------------------
    context.close()
    browser.close()
