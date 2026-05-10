import pytest

# 在 fixture 中定義 params
@pytest.fixture(params=[("admin", "1234"), ("guest", "guest123")], scope="session")
def user_credentials(request):
    # request.param 會依序取得 params 列表中的每一個元素
    print(f"\n[Fixture] 正在準備憑證: {request.param}")
    return request.param

def test_login(user_credentials):
    username, password = user_credentials
    print(f"[Test] 正在測試登入，帳號為: {username}")
    assert username in ["admin", "guest"]


@pytest.fixture(params=["admin", "guest"])
def user_session(request):  # request 一定要放，因為資料在request這個物件裡面
    # Setup: 模擬為不同權限的使用者建立 Session
    user = request.param
    print(f"\n[Setup] 為 {user} 建立連線")

    yield user  # 回傳給測試函式

    # Teardown: 測試跑完後清理連線
    print(f"[Teardown] 關閉 {user} 的連線")


def test_login_with_session(user_session):
    print(f"[Test] 執行測試，當前使用者是: {user_session}")