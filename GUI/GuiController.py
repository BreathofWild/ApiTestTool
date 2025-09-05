from PostUtil.PostUtil import PostUtil
class GuiController():

    def __init__(self,url , json_text = None):
        # 设置请求头
        self.test_headers = {
            'Content-Type': 'application/json'
        }
        self.postRequest = PostUtil(url = url,headers = self.test_headers)

        if json_text != None:
            self.postRequest.updateData(json_text)

    def sendRequest(self):
        self.postRequest.post_once(content = '我什么都不知道')