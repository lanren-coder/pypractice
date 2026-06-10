"""
整合菜单，将前面几个功能整合在一起
1，创建主程序入口和无限循环框架
2，打印清晰的功能菜单
3，获取用户的选择输入
4，根据选择执行对应功能
5，为每个功能添加参数输入
"""
from Batch_organization import move_files
from RenameFile import replace_file_name
from Excel_combine import combine_excel
# import pandas as pg
# import glob
# import os
# import shutil

# def move_files(path):
#     # 遍历该文件夹下的所有项目
#     for item in os.listdir(path):
#         # 判断该项目是否是文件，如果是就继续，如果不是就跳过这次循环
#         item_path = os.path.join(path, item)
#         if not os.path.isfile(item_path):
#             continue
#         # 获取该文件的扩展名（不带.号）
#         folder_name = os.path.splitext(item)[1][1:]
#     # 判断该路径下是否存在该扩展名的文件夹，如果不存在则创建
#         if not os.path.isdir(os.path.join(path, folder_name)):
#             os.mkdir(os.path.join(path, folder_name))
#     # 得到该文件的完整路径，将其移动到对应的文件夹下
#         shutil.move(item_path, os.path.join(path, folder_name, item))
#     pass
#
#
# def replace_file_name(path, str1, str2):
#     # 遍历所有项目，判断该项目是否是文件，如果是就继续，如果不是就跳过这次循环
#     for item in os.listdir(path):
#         item_path = os.path.join(path, item)
#         if os.path.isdir(item_path):
#             replace_file_name(item_path, str1, str2)
#         elif  os.path.isfile(item_path):
#         # 判断项目名称中是否含有str1，如果没有则跳过这次循环
#             if str1 not in item:
#                 continue
#         #如果项目名称中包含str1，则将名称中的str1替换为str2
#             else:
#                 new_name = item.replace(str1, str2)
#                 new_path = os.path.join(path, new_name)
#                 shutil.move(item_path, new_path)
#     pass
#
# def combine_excel(path):
#     # 获取所有Excel文件路径
#     all_Excelfiles = glob.glob(path + "/*.xlsx")
#     # 创建一个空列表来存放读取到工作表
#     all_data = []
#     for file in all_Excelfiles:
#         # 读取第一个工作表
#         data = pg.read_excel(file, sheet_name=0)
#         # 将读到的DataFrame加到列表中
#         all_data.append(data)
#     # 合并所有数据
#     all_data = pg.concat(all_data, axis=1)
#     # 保存合并结果
#     if not os.path.exists(path +"/result.xlsx"):
#         all_data.to_excel(path +"/result.xlsx", index=False)
#     else:
#         print("文件已存在，未覆盖")
#     pass

def main():
    while True:
        print("\n=== 自动化办公小助手 ===")
        print("1. 批量整理文件（按扩展名移动）")
        print("2. 批量重命名（替换关键词）")
        print("3. 合并Excel文件")
        print("0. 退出")
        choice = input("请选择功能：")

        if choice == "0":
            print("bye")
            break

        elif choice == "1":
            path = input("请输入文件夹路径：")
            move_files(path)

        elif choice == "2":
            path = input("请输入文件夹路径：")
            str1 = input("请输入要替换的关键词：")
            str2 = input("请输入替换后的关键词：")
            replace_file_name(path, str1, str2)

        elif choice == "3":
            path = input("请输入文件夹路径：")
            combine_excel(path)

        else:
            print("无效的选择")
        pass


if __name__ == "__main__":
    main()
















