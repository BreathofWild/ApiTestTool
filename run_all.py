# This is a sample Python script.
import logging

from IOUtil.IOUtil import IOExcelUtil
from PostUtil.PostUtil import PostUtil
import threading
def postTest(file_path,test_sheet_name):
    test_headers = {
        'Content-Type': 'application/json'
    }
    test_url = 'http://14.103.201.135:9997/v1/chat/completions'
    test_post = PostUtil(test_url, test_headers)
    io = IOExcelUtil(file_path=file_path)
    case_data = io.ReadExcelIncolumn(sheet_name=test_sheet_name)
    index = 2
    for data_once in case_data:
        str = test_post.post_once(content=data_once)
        io.writeExcelIncolumn(sheet_name=test_sheet_name, index=index, value=str)
        index = index + 1

file_path = '0317-test.xlsx'

io = IOExcelUtil(file_path=file_path)
print(io.sheets_lenth)
print(io.sheets_all)
print(io.sheets_all[1])

if __name__ == "__main__":
    threads=[]
    # 创建并启动线程
    for i in range(io.sheets_lenth):
        # 创建线程对象，target 参数指定目标函数，args 参数传递函数的参数
        logging.info(f"线程 {i} 开始启动")
        thread = threading.Thread(target=postTest, args=(file_path,io.sheets_all[1],))
        threads.append(thread)
        thread.start()
    # 等待所有线程执行完毕
        for thread in threads:
            thread.join()

    logging.info("所有线程执行完毕")

