from playwright.sync_api import Playwright

ordersPayLoad = {
    "orders": [
        {
            "country": "India",
            "productOrderedId": "6960eac0c941646b7a8b3e68"
        }
    ]
}

class APIUtils:

    def getToken(self,playwright:Playwright, user_credential):
        user_email = user_credential['userEmail']
        user_password = user_credential['password']
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response =api_request_context.post(url="/api/ecom/auth/login",
                                 data= { "userEmail":  user_email,
                                         "userPassword": user_password
                                        }) # 現在 user_email 跟 password的資料都被放到額外的json file了
                                           # 以後改資料都不用動這段code，不用重新理解。
        assert response.ok
        # 確保這個回傳status code 是成功的
        print(response.json())
        # json裡面會包含Token
        responseBody = response.json()
        return responseBody["token"]
        # 把token filter出來 且回傳



    def createOrder(self, playwright:Playwright, user_credential):
        token = self.getToken(playwright, user_credential)
        api_request_context =  playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        # 這裡不會創造 new_Page，因為是API testing
        response = api_request_context.post("api/ecom/order/create-order",
                                 data= ordersPayLoad,
                                 headers= {"Authorization": token,
                                           "Content-Type": "application/json"})
        # 需要給Post 你的url，可以從網頁的檢查 > Network > Headers 找到
        # Payload (Json 資料)
        # Content-Type 有時候不輸入也可以，但建議補上比較安全，確保輸入格式是你要求的

        print(response.json())
        responseBody = response.json()
        orderId= responseBody["orders"][0]
        return orderId
        # 因為回傳是個list，需要index把裡面的str傳出來