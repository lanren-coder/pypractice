"""
把一个指定文件夹里的所有文件，按扩展名移动到子文件夹
"""

import os
import shutil

def move_files(path):
    # 遍历该文件夹下的所有项目
    for item in os.listdir(path):
        # 判断该项目是否是文件，如果是就继续，如果不是就跳过这次循环
        item_path = os.path.join(path, item)
        if not os.path.isfile(item_path):
            continue
        # 获取该文件的扩展名（不带.号）
        folder_name = os.path.splitext(item)[1][1:]
    # 判断该路径下是否存在该扩展名的文件夹，如果不存在则创建
        if not os.path.isdir(os.path.join(path, folder_name)):
            os.mkdir(os.path.join(path, folder_name))
    # 得到该文件的完整路径，将其移动到对应的文件夹下
        shutil.move(item_path, os.path.join(path, folder_name, item))





# def organize_by_extension(folder_path):
#     """
#     将 folder_path 下的所有文件，按扩展名移动到对应的子文件夹中
#     例如：test.pdf -> test/pdf/  (文件夹名为 pdf)
#     """
#     # 确保传入的路径存在
#     if not os.path.isdir(folder_path):
#         print(f"错误：文件夹 {folder_path} 不存在")
#         return
#
#     # 遍历文件夹内的所有条目
#     for item in os.listdir(folder_path):
#         item_path = os.path.join(folder_path, item)
#
#         # 只处理文件，跳过子文件夹
#         if not os.path.isfile(item_path):
#             continue
#
#         # 获取扩展名（如 ".pdf"），然后去掉点号作为文件夹名
#         ext = os.path.splitext(item)[1]  # 例如 ".pdf"
#         if ext == "":  # 没有扩展名的文件，可以放到 "no_extension" 文件夹
#             folder_name = "no_extension"
#         else:
#             folder_name = ext[1:]  # 去掉开头的点号，得到 "pdf"
#
#         # 目标子文件夹的完整路径
#         target_folder = os.path.join(folder_path, folder_name)
#
#         # 如果子文件夹不存在，则创建
#         if not os.path.isdir(target_folder):
#             os.makedirs(target_folder)
#             print(f"创建文件夹：{target_folder}")
#
#         # 移动文件
#         target_path = os.path.join(target_folder, item)
#         shutil.move(item_path, target_path)
#         print(f"移动文件：{item} -> {folder_name}/")
#
#
#
# organize_by_extension(r"C:\Users\lan\Desktop\test")










