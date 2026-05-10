from playwright.sync_api import Page, expect, Playwright
import time

def test_playwright_basics(playwright):
    browser = playwright.chromium.launch(headless = False)
    # chromium engine 用在Chrome or Microsoft Edge 都是一樣的體驗
    # default 會執行 headless mode，而且會執行比較快
    # headless False 就可以vitual see 它是怎麼進行的
    context =  browser.new_context() # do some operation, login->
    # return object context
    # 開無痕模式
    # 你要是用同個瀏覽器登入，在嘗試登入一次無法(因為第一次登入已經進去到dashboard了)
    # 此時需要再開一個瀏覽器，否則會被前個瀏覽器的cookies or cached data影響
    page = context.new_page()
    # 開新分頁，且這分頁叫做object page
    page.goto("https://google.com/")
    # 到這個網址

# 執行上面那段可以cover大部分case (因為大多數人用Chrome & Edge 瀏覽器)

def test_playwright_shortcut(page:Page):
    page.goto("https://youtube.com/")

def test_core_locators(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username: ").fill("eason")
    page.get_by_label("Password:").fill("secret")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
  #  page.get_by_role("link", name="term and conditions").click()
    page.get_by_role("button", name="Sign in").click()
    # 如果有多數button，可以篩選你是對哪個button下指令

    expect(page.get_by_text("Incorrect username/password.")).to_be_visible()
    # 如果要等特定element 出現，在Selenium 需要寫要等待
    # 但在Playwright 會直接幫你auto-wait
    # 不需要寫任何code，詳細可以去看Office Doc

    time.sleep(5)

def test_firefox_browser(playwright:Playwright):
    firefoxBrower =playwright.firefox.launch(headless = False)
    context =firefoxBrower.new_context()
    page = context.new_page()

    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username: ").fill("eason")
    page.get_by_label("Password:").fill("secret")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("button", name="Sign in").click()
    expect(page.get_by_text("Incorrect username/password.")).to_be_visible()
    time.sleep(3)