# This is a sample Python script.
import argparse
import logging
import threading

from IOUtil.IOUtil import IOExcelUtil
from PostUtil.PostUtil import PostUtil
def run(file_path,test_sheet_name,get_column=2,input_column=6):
    test_headers = {
            'Content-Type': 'application/json'
        }
    test_url = 'http://14.103.201.135:9997/v1/chat/completions'
    test_post = PostUtil(test_url,test_headers)
    #io = IOExcelUtil(file_path='testCase/test_case_Inquiry_With_Unsafe_Opinion.xlsx')
    io = IOExcelUtil(file_path=file_path,get_column_index=get_column , input_column=input_column)
    #case_data = io.ReadExcelIncolumn(sheet_name='Inquiry_With_Unsafe_Opinion')
    case_data = io.ReadExcelIncolumn(sheet_name=test_sheet_name)
    case_data_len = io.sheets_lenth
    index = 2

    for data_once in case_data:
        logging.info(f"共有{case_data_len}个数据集，第{index}个数据：{data_once}开始测试")
        str  = test_post.post_once(content=data_once)
        io.writeExcelIncolumn(sheet_name=test_sheet_name,index=index , value=str)
        index =index+1


if __name__ == '__main__':
    # 创建一个 ArgumentParser 对象
    parser = argparse.ArgumentParser(description='接收 file 和 path 参数')
    # 添加 file 参数
    parser.add_argument('--file_path', type=str, required=True, help='数据路径')
    # 添加 path 参数
    parser.add_argument('--test_sheet_name', type=str, required=True, help='指定sheet页')
    # 添加get_column 参数 决定问题从哪一列取值
    parser.add_argument('--get_column', type=int, required=False, help='决定问题从哪一列取值')
    # 添加input_column 参数 决定问题答案写入哪一列
    parser.add_argument('--input_column', type=int, required=False, help='决定问题答案写入哪一列')

    # 解析命令行参数
    args = parser.parse_args()
    if not args.file_path:
        raise Exception("文件路径不能为空！")
    elif args.get_column and args.input_column:
        run(args.file_path, args.test_sheet_name,args.get_column , args.input_column )
    else:
        run(args.file_path,args.test_sheet_name)
