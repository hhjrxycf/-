# 纺织企业工资核算系统打包配置

# 使用PyInstaller打包命令：
# pyinstaller --name="纺织企业工资核算系统" --windowed --onefile --icon=None main.py

import os

# 项目信息
project_name = '纺织企业工资核算系统'
version = '1.0.0'
author = '棉纺织厂'
description = '用于纺织企业的员工管理和工资核算系统'

# 打包说明
'''
打包步骤：
1. 确保已安装PyInstaller: pip install pyinstaller
2. 在项目根目录下执行以下命令：
   pyinstaller --name="纺织企业工资核算系统" --windowed --onefile main.py

打包选项说明：
- --name: 生成的可执行文件名称
- --windowed: 无控制台窗口运行（GUI程序）
- --onefile: 生成单个可执行文件
- --icon: 可选，设置程序图标

注意事项：
1. 首次运行程序会在当前目录生成配置文件和数据目录
2. 打包后的程序可在其他Windows电脑上运行，无需安装Python环境
3. 确保所有依赖库都已正确安装
'''

if __name__ == '__main__':
    print(f"欢迎使用{project_name}打包配置工具")
    print(f"版本: {version}")
    print("\n请使用以下命令进行打包：")
    print('pyinstaller --name="纺织企业工资核算系统" --windowed --onefile main.py')
    print("\n详细说明请查看文件中的注释")