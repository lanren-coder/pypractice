"""
读取某个文件夹下所有的.xlsx文件，把每个文件的第一个工作表(sheet)的所有行，合并到一个新的Excel文件中

1，导入pandas as pd，以及glob
2，定义函数
3，获取所有Excel文件路径
4，创建一个空列表来存放读取到的工作表
5，遍历每个Excel文件，读取第一个工作表
6，将读到的DataFrame加到空列表中
7，合并所有数据
8，保存合并结果
"""
import pandas as pg
import glob
import os

def combine_excel(path):
    # 获取所有Excel文件路径
    all_Excelfiles = glob.glob(path + "/*.xlsx")
    # 创建一个空列表来存放读取到工作表
    all_data = []
    for file in all_Excelfiles:
        # 读取第一个工作表
        data = pg.read_excel(file, sheet_name=0)
        # 将读到的DataFrame加到列表中
        all_data.append(data)
    # 合并所有数据
    all_data = pg.concat(all_data, axis=1)
    # 保存合并结果
    if not os.path.exists(path +"/result.xlsx"):
        all_data.to_excel(path +"/result.xlsx", index=False)
    else:
        print("文件已存在，未覆盖")
"""
合并时需要保证横向合并时各数据表同行，纵向合并时各数据表同列
"""





























