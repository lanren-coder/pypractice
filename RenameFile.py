"""



将路径为Path的文件夹以及其子文件夹中所有名称中含有str1的文件替换成str2



"""

import os
import shutil

def replace_file_name(path, str1, str2):
    # 遍历所有项目，判断该项目是否是文件，如果是就继续，如果不是就跳过这次循环
    for item in os.listdir(path):
        item_path = os.path.join(path, item)
        if os.path.isdir(item_path):
            replace_file_name(item_path, str1, str2)
        elif  os.path.isfile(item_path):
        # 判断项目名称中是否含有str1，如果没有则跳过这次循环
            if str1 not in item:
                continue
        #如果项目名称中包含str1，则将名称中的str1替换为str2
            else:
                new_name = item.replace(str1, str2)
                new_path = os.path.join(path, new_name)
                shutil.move(item_path, new_path)







