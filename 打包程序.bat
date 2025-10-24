@echo off

REM 棉纺织厂工资核算系统 - 自动打包脚本
REM 此脚本使用PyInstaller将Python程序打包为可执行文件

echo ====================================
echo 棉纺织厂工资核算系统 - 打包脚本
echo ====================================

REM 检查是否已安装PyInstaller
pip show pyinstaller > nul
if %errorlevel% neq 0 (
    echo 正在安装PyInstaller...
    pip install pyinstaller
    if %errorlevel% neq 0 (
        echo 安装PyInstaller失败！请手动安装。
        pause
        exit /b 1
    )
)

REM 安装所有依赖项
echo 正在安装所需依赖项...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo 安装依赖项失败！
    pause
    exit /b 1
)

REM 创建输出目录
mkdir output 2>nul

REM 使用spec文件进行打包
echo 开始打包程序...
pyinstaller --clean --distpath output/dist --workpath output/build main.spec

REM 检查打包是否成功
if %errorlevel% neq 0 (
    echo 打包失败！
    pause
    exit /b 1
)

REM 复制必要的文件到输出目录
xcopy logs output/dist /E /I 2>nul

REM 打包完成提示
echo ====================================
echo 打包完成！
echo 可执行文件位置: output/dist/棉纺织厂工资核算系统.exe
echo 请将整个dist目录复制到目标计算机使用。
echo ====================================
pause