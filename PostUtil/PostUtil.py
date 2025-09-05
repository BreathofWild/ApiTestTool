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
    def updateData(self,data ):
        # 确保将JSON字符串解析为字典
        if isinstance(data, str):
            self.data = json.loads(data)  # 关键：解析字符串为字典
        else:
            self.data = data  # 如果已经是字典，直接赋值

    def post_once(self, content=None):
        # 处理content为None的情况，避免后续赋值出错
        if content is None:
            content = ""
        self.data["messages"][0]["content"] = content

        try:
            # 发送 POST 请求
            response = requests.post(self.url, headers=self.headers, json=self.data)

            if response.status_code == 200:
                logging.info(f"请求成功，向AI提问:{content};")
                content_text = ""  # 初始化为空字符串，确保类型安全

                for line in response.iter_lines():
                    if line:
                        try:
                            # 解码并处理行数据
                            line_str = line.decode('utf-8').lstrip('data: ')
                            if line_str.strip() == '[DONE]':
                                logging.debug("检测到[DONE]字样，本次问答结束")
                                break

                            json_data = json.loads(line_str)
                            choices = json_data.get('choices', [])
                            for choice in choices:
                                delta = choice.get('delta', {})
                                # 确保content始终是字符串（即使为None也转为空字符串）
                                content_part = delta.get('content', '') or ""
                                content_text += content_part  # 这里不会再出现None

                        except json.JSONDecodeError:
                            logging.warning(f"JSON 解析出错，跳过该行: {line_str}")
                        except Exception as e:
                            logging.warning(f"处理行数据出错: {str(e)}，跳过该行")

                logging.debug("拼接后的原始内容：")
                logging.debug(content_text)

                # 优化：合并提取逻辑，修复索引计算错误
                # 注意：查找的字符串和偏移量要匹配（"think>"长度为6）
                start_mark = "think>"
                start_index = content_text.find(start_mark)
                if start_index != -1:
                    # 正确计算偏移量：使用查找的字符串长度
                    start_index += len(start_mark)
                    result = content_text[start_index:].rstrip("\n")
                else:
                    # 未找到标记时，返回全部内容（避免result未定义）
                    result = content_text

                return result

            else:
                logging.error(f"请求失败，状态码：{response.status_code}")
                logging.error(response.text)
                return None  # 明确返回None表示失败

        except requests.RequestException as e:
            logging.error(f"请求发生错误：{e}")
            return None