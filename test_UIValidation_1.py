import time

from playwright.sync_api import Page, expect


def test_UIValidationDynamicScript(page:Page):
    #iphone X, Nokia Edge -> verify 2 items are showing in cart
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username: ").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("button", name="Sign in").click()
    iphoneProfuct = page.locator("app-card").filter(has_text="iphone X")
    # 用tag 搜尋會有四筆，此時再用filter 找特定文字
    iphoneProfuct.get_by_role("button").click()
    # iphone 的section 只會有一個buuton
    nokiaProfuct = page.locator("app-card").filter(has_text="Nokia Edge")
    nokiaProfuct.get_by_role("button").click()
    page.get_by_text("checkout").click()
    # 整個page就一個checkout而已
    expect(page.locator(".media-body")).to_have_count(2)
    # 預期購物車有2個 items

    time.sleep(2)

def test_childWindowHandle(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")

    with page.expect_popup() as newPage_info:
        page.locator(".blinkingText").filter(has_text="Free Access to InterviewQues/ResumeAssistance/Material").click()
        # 點擊CSS class的 那個閃的連結，假設有兩個，記得加特徵，我這裡是放has_text
        childPage = newPage_info.value
        # page 是給主要第一個畫面的，這個childPage 就是子畫面
        # 在這childPage 以下的actions 都跟之前一樣都可以做
        text = childPage.locator(".red").text_content()
        # 把class name = red 的內容，放到text裡面
        print(text)
        # Terminal 檢查是否回傳值正確
        time.sleep(2)
        words = text.split("at")
        email = words[1].strip().split(" ")[0]
        assert email == "mentor@rahulshettyacademy.com"
