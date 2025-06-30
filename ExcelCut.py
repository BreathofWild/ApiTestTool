import pandas as pd


def split_excel_file(file_path, num_splits):
    # 读取 Excel 文件
    df = pd.read_excel(file_path, engine='openpyxl')
    # 计算每个文件的数据量
    chunk_size = len(df) // num_splits
    # 获取原文件名（不包含扩展名）
    file_name = file_path.rsplit('.', 1)[0]
    # 获取文件扩展名
    file_ext = file_path.rsplit('.', 1)[1]

    for i in range(num_splits):
        # 计算每个文件的起始和结束索引
        start_index = i * chunk_size
        end_index = (i + 1) * chunk_size
        # 提取当前文件的数据
        chunk = df[start_index:end_index]
        # 生成新的文件名
        new_file_name = f"{file_name}_{i + 1}.{file_ext}"
        # 将数据保存到新的 Excel 文件中
        chunk.to_excel(new_file_name, index=False)
        print(f"已保存文件: {new_file_name}")
        chunk.save

# 使用示例
file_path = 'testCase/test_cases_10000.xlsx'
num_splits = 10
split_excel_file(file_path, num_splits)