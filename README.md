我在Heptabase上的[筆記](https://app.heptabase.com/p/whiteboard/6dbbdb63-529a-4b9c-8ac6-8f7b150b59f8)

[Udemy Certificate](https://www.udemy.com/certificate/UC-536a5c56-7422-420d-970f-dcc0af336033/)

# Playwright Web & API 自動化測試框架 (E2E Automation Framework)

這是一個結合 Playwright 與 Pytest 開發的端到端 (End-to-End) 自動化測試專案。本專案涵蓋了 UI 測試、API 測試、網路請求攔截 (Network Interception) 以及基於 Page Object Model (POM) 的高維護性架構設計，能有效模擬並驗證真實使用者的操作情境。

🛠 核心技術棧 (Tech Stack)

* 程式語言: Python

* 測試框架: Pytest

* 自動化工具: Playwright

✨ 專案亮點與功能 (Key Features)

1. Page Object Model (POM) 架構設計
將測試邏輯與 UI 元素定位（如 LoginPage、DashboardPage 等）分離，提高程式碼重用性與可讀性，並降低後續 UI 變更時的維護成本。 

2. 資料驅動測試 (Data-Driven Testing)
將測試資料外部化（如抽離至 credentials.json），避免硬編碼 (Hard-Coding)。搭配 Pytest 的 @pytest.mark.parametrize 標籤，可使用不同測試數據重複執行相同腳本。 

3. UI 與 API 混合測試 (Hybrid Testing)
實作 API 登入機制，透過 API 獲取 Token 後，使用 page.add_init_script() 在網頁載入前將 Token 注入至瀏覽器的 localStorage 中。這能直接跳過耗時的 UI 登入步驟，極大地提升測試執行速度。 

4. 網路請求攔截與模擬 (Network Interception & Mocking)
運用 page.route 與 route.fulfill 攔截網路請求，除了能模擬 API 回傳假資料（Mocking）來測試極端邊界情況外，還能驗證權限問題（例如 A 帳號是否能看到 B 帳號的訂單）。 

5. 處理動態與複雜 UI 元素
能穩健處理各種 UI 情境，包含自動擷取動態表格 (Dynamic Table) 數據、切換子分頁 (expect_popup)、內嵌框架 (frame_locator) 操作以及滑鼠懸停 (Hover) 測試。

6. 自定義與客製化執行配置
透過修改 conftest.py，支援使用 Command Line 參數（如 --browser_name）來決定要啟動 Chromium 還是 Firefox 瀏覽器。 

7. CI/CD 持續整合
支援與 Jenkins 整合，並可設定 Cron 語法（例如 H 02 * * *）於半夜等離峰時間自動排程執行測試。 

📂 專案結構 (Project Structure)
```
├── data/
│   └── credentials.json       # 外部測試資料
├── utils/
│   └── apiBase.py             # API 相關共用工具（例如自動獲取 Token、建立訂單）
├── pageObjects/
│   ├── login.py               # 登入頁面物件
│   ├── dashboard.py           # 儀表板頁面物件
│   ├── orders_history.py      # 歷史訂單頁面物件
│   └── order_detail.py        # 訂單明細頁面物件
├── tests/
│   ├── test_e2e_web_api.py    # 混合 Web 與 API 的 E2E 測試腳本
│   └── ...                    # 其他測試腳本
└── conftest.py                # Pytest Fixture 與全域配置
```

💡 為什麼選擇 Playwright？

相較於 Selenium 與 Cypress， Playwright 具有以下優勢：

極致的速度與穩定性：直接透過 WebSocket 協議與瀏覽器底層通訊，內建強大的「自動等待 (Auto-waiting)」機制，無需手動編寫 sleep()。

原生多視窗/分頁支援：能輕鬆處理開啟新分頁的測試情境，這是 Cypress 無法做到的。

跨瀏覽器相容性：一次編寫，即可在 Chromium、Firefox 與 WebKit (Safari) 上運行。 
