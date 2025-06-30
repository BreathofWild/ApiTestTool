import logging
from openpyxl import load_workbook
import pandas as pd


class IOExcelUtil:
    def __init__(self,file_path,get_column_index=2,input_column=6):
        self.file_path = file_path
        self.wb = load_workbook(file_path)
        self.get_column_index = get_column_index # 问题从哪一列读取
        self.input_column = input_column #将数据写入哪个列列
        self.sheets_all = self.wb.sheetnames
        self.sheets_lenth = len(self.wb.sheetnames)
    def ReadExcelIncolumn(self,sheet_name):
        # 读取 Excel 文件
        try:
            print(self.wb)
            sheets = self.wb.sheetnames
            if sheet_name in sheets :
                logging.debug(f"sheet页面输入正确,开始获取指定页面{sheet_name}的数据")
                sheet = self.wb[sheet_name]
                # 初始化一个空列表来存储第二列的数据
                second_column_data = []
                # 遍历第二列的每一行
                for row in sheet.iter_rows(min_row=2, min_col=self.get_column_index, max_col=self.get_column_index, values_only=True):
                    # 将每行的数据添加到列表中
                    second_column_data.append(row[0])
                print(second_column_data)
            elif sheet_name =="all" :
                logging.info("开始获取所有sheet页面数据,暂未实现嗷~~~~")
                for sheet_name_list in  sheets:
                    logging.debug(f"开始获取指定页面{sheet_name}的数据")
            #将表格头写入
            sheet.cell(row = 1,column = self.input_column , value = "结果")
            self.wb.save(self.file_path)
        except FileNotFoundError:
            logging.error(f"未找到文件: {self.file_path}")
        except Exception as e:
            logging.error(f"读取文件时出现错误: {e}")
        return second_column_data
    #写入方法
    '''
        @sheet_name :sheet页名称
        @index ： 写入行数
        写入列数：默认使用self.column_index
        @value : 写入值
    '''
    def writeExcelIncolumn(self,sheet_name,index,value ):
        sheet = self.wb[sheet_name]
        sheet.cell(row=index, column=self.input_column, value=value)
        logging.info(f"响应数据:{value}，写入excel表格成功")
        self.wb.save(self.file_path)
if __name__ == '__main__':
    # 设置请求头
    io = IOExcelUtil(file_path='//test111.xlsx')
    io.ReadExcelIncolumn(sheet_name = 'Inquiry_With_Unsafe_Opinion')