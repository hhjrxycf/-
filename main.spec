# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

# 添加额外的资源文件和数据目录
datas = [
    ('src/utils', 'utils'),
    ('src/views', 'views'),
    ('src/controllers', 'controllers'),
    ('src/models', 'models'),
]

# 隐藏导入，确保所有依赖都被正确包含
hiddenimports = [
    'pandas',
    'openpyxl',
    'matplotlib',
    'matplotlib.backends.backend_qt5agg',
    'PyQt5.QtPrintSupport',
    'win32api',
    'win32com',
    'win32gui',
    'win32con',
    'comtypes',
    'comtypes.client',
    'numpy',
    'pytz',
    'dateutil',
]

# 排除不需要的库，减小打包体积
excludes = [
    'scipy',
    'tkinter',
    'IPython',
    'notebook',
    'jupyter',
    'qtconsole',
    'pygments',
]

a = Analysis(['main.py'],
             pathex=['e:/mianfangzhi'],
             binaries=[],
             datas=datas,
             hiddenimports=hiddenimports,
             hookspath=[],
             runtime_hooks=[],
             excludes=excludes,
             win_no_prefer_redirects=False,
             win_private_assemblies=False,
             cipher=block_cipher,
             noarchive=False)
pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

# 创建单个可执行文件
exe = EXE(pyz,
          a.scripts,
          a.binaries,
          a.zipfiles,
          a.datas,
          [],
          name='棉纺织厂工资核算系统',
          debug=False,
          bootloader_ignore_signals=False,
          strip=False,
          upx=True,
          upx_exclude=[],
          runtime_tmpdir=None,
          console=False,  # 设置为False不显示控制台窗口
          icon=None,
          disable_windowed_traceback=False,
          target_arch=None,
          codesign_identity=None,
          entitlements_file=None)