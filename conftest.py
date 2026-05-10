import pytest


def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default="chrome", help="browser selection"
    )
    # parser.addoption(
    #     "--url_name", action="store", default="https://rahulshettyacademy.com/client", help="url selection"
    # )  可以用這樣的方式也讓url 可以做客製化


@pytest.fixture(scope="session")
def user_credentials(request):  # request 是 global 參數
    return request.param
    # 把json file 傳出去
    # param = parameter 參數


@pytest.fixture
def browser_instance(playwright, request):
    browser_name = request.config.getoption("browser_name")
#   url_name = request.config.getoption("url_name")
    if browser_name == "chrome":
        browser = playwright.chromium.launch(headless=False)
    elif browser_name == "firefox":
        browser = playwright.firefox.launch(headless=False)

    context = browser.new_context()
    page = context.new_page()
    yield page  #可以是return 這裡 不過yield會把object還回來，並保留所有變數狀態
    context.close()
    browser.close()