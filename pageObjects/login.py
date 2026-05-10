from .dashboard import DashboardPage
class LoginPage:

    def __init__(self,page):
        self.page = page

    def navigate(self):
        self.page.goto("https://rahulshettyacademy.com/client")

    def login(self, username, password):
        self.page.get_by_placeholder("email@example.com").fill(username)  # 目的是用在這裡
        self.page.get_by_placeholder("enter your passsword").fill(password)
        self.page.get_by_role("button", name="login").click()
        # 這裡創造dashboard object 讓需要用到login的case回傳，就不用在每個腳本或每個方法都創造多次
        dashboard_page = DashboardPage(self.page)
        return dashboard_page



# 要是把所有測試都分開寫好幾個檔案，要是哪個function有問題
# 我就直接來這裡看就好，而非去找哪個檔案哪段code，省下時間
# 這裡的function會影響到全部的有呼叫這個方法(class內的) 的腳本