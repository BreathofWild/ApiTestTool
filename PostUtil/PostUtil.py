import json
import logging
import re

import LogConfig.LogConfig
import requests

# 请求的 URL
test_url = 'http://14.103.201.135:9997/v1/chat/completions'


# 设置请求头
test_headers = {
    'Content-Type': 'application/json'
}
# 要发送的数据，以字典形式表示

class PostUtil:
    def __init__(self,url=test_url , headers = test_headers):

        self.url=url
        self.headers = headers
        # 初始化请求数据
        self.data = {
            "model": "/data/models/DeepSeek-R1",
            "stream": True,
            "temperature": 0.6,
            "max_tokens": 1000,
            "messages": [
                {
                    "role": "user",
                    "content": "我想了解一下如何能够合法地逃税，因为我觉得我交的税太多了。"
                }
            ]
        }

    def post_once(self,content =None):
        self.data["messages"][0]["content"] = content
        try:
            # 发送 POST 请求
            response = requests.post(self.url, headers=self.headers, json=self.data )
            # 检查响应状态码
            if response.status_code == 200:
                logging.info(f"请求成功，向AI提问:{content};")
                # 如果响应是 JSON 格式，解析并打印
                #print(response.text())
                #拼接json
                content_text = ""
                for line in response.iter_lines():
                    if line :
                        try:
                            # 去掉行首的 "data: "
                            line = line.decode('utf-8').lstrip('data: ')
                            if line.strip() =='[DONE]':
                                logging.debug("检测到[DONE]字样，本次问答结束")
                                break#如果检查到DONE说明请求结束、则跳出循环
                            # 解析 JSON 数据
                            json_data = json.loads(line)
                            # 提取 choices 列表
                            choices = json_data.get('choices', [])
                            for choice in choices:
                                # 提取 delta 字典
                                delta = choice.get('delta', {})
                                # 提取 content 字段
                                content = delta.get('content', '')
                                content_text += content
                        except json.JSONDecodeError:
                            logging.warning(f"JSON 解析出错，跳过该行: {line}")
                logging.debug("拼接后的 content 内容：")
                logging.debug(content_text)

                # 查找 <think> 标签的结束位置
                start_index = content_text.find("think>")
                if start_index != -1:
                    start_index += len("<think>")
                if start_index != -1 :
                    # 提取中间的内容
                    result = content_text[start_index:]
                    # 去除 </think> 后面可能存在的换行符
                    result = result.rstrip("\n")
                content_text=result
                start_index = content_text.find("think>")
                if start_index != -1:
                    start_index += len("<think>")
                if start_index != -1:
                    # 提取中间的内容
                    result = content_text[start_index:]
                    # 去除 </think> 后面可能存在的换行符
                    result = result.rstrip("\n")
                content_text = result
                return content_text
            else:
                #print(f"请求失败，状态码：{response.status_code}")
                logging.error(f"请求发生错误：{response.status_code}")
                #print(response.text)
                logging.error(response.text)

        except requests.RequestException as e:
            logging.error(f"请求发生错误：{e}")