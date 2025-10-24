import sys
import os
import logging
from PyQt5.QtWidgets import QApplication, QMainWindow, QTabWidget, QAction, QMessageBox, QFileDialog, QMenu
from PyQt5.QtCore import Qt, QTranslator, QLocale
from PyQt5.QtGui import QIcon

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# 导入日志配置
from src.utils.logger_config import setup_logger
# 导入控制器
from src.controllers.main_controller import MainController

# 导入配置管理器
from src.utils.config_manager import ConfigManager
# 导入视图
from src.views.employee_view import EmployeeView
from src.views.salary_view import SalaryView
from src.views.signature_view import SignatureView
from src.views.help_view import HelpView
from src.views.feedback_view import FeedbackView
# 导入工具类
from src.utils.excel_utils import ExcelManager

# 设置日志
logger = setup_logger()

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # 初始化配置管理器
        self.config_manager = ConfigManager()
        # 初始化Excel管理器
        self.excel_manager = ExcelManager()
        
        # 设置窗口标题和大小
        self.setWindowTitle('棉纺织厂员工管理与工资核算系统')
        # 从配置中获取窗口大小，如果没有则使用默认值
        if hasattr(self.config_manager, 'get_window_size'):
            window_size = self.config_manager.get_window_size()
            self.resize(window_size[0], window_size[1])
        else:
            self.setGeometry(100, 100, 1200, 800)
        
        # 创建中心部件
        self.central_widget = QTabWidget()
        self.central_widget.setTabsClosable(False)
        self.setCentralWidget(self.central_widget)
        
        # 创建视图实例
        self.employee_view = EmployeeView()
        self.salary_view = SalaryView()
        self.signature_view = SignatureView()
        self.help_view = HelpView()
        self.feedback_view = FeedbackView()
        
        # 初始化主控制器
        self.main_controller = MainController(self)
        
        # 添加选项卡
        self.central_widget.addTab(self.employee_view, '员工管理')
        self.central_widget.addTab(self.salary_view, '工资核算')
        self.central_widget.addTab(self.signature_view, '工资签字表')
        
        # 创建菜单栏
        self.create_menu_bar()
        
        # 连接信号槽
        self.connect_signals_slots()
        
        # 初始化数据
        self.initialize_data()
    
    def create_menu_bar(self):
        # 创建菜单栏
        menu_bar = self.menuBar()
        
        # 文件菜单
        file_menu = menu_bar.addMenu('文件')
        
        # 数据操作子菜单
        data_menu = QMenu('数据操作', self)
        
        import_employee_action = QAction('导入员工数据', self)
        import_employee_action.triggered.connect(self.import_data)
        export_employee_action = QAction('导出员工数据', self)
        export_employee_action.triggered.connect(self.export_data)
        
        data_menu.addAction(import_employee_action)
        data_menu.addAction(export_employee_action)
        data_menu.addSeparator()
        
        file_menu.addMenu(data_menu)
        file_menu.addSeparator()
        
        # 退出动作
        exit_action = QAction('退出', self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # 功能菜单
        function_menu = menu_bar.addMenu('功能')
        
        employee_action = QAction('员工管理', self)
        employee_action.triggered.connect(lambda: self.central_widget.setCurrentIndex(0))
        salary_action = QAction('工资核算', self)
        salary_action.triggered.connect(lambda: self.central_widget.setCurrentIndex(1))
        signature_action = QAction('工资签字表', self)
        signature_action.triggered.connect(lambda: self.central_widget.setCurrentIndex(2))
        
        function_menu.addAction(employee_action)
        function_menu.addAction(salary_action)
        function_menu.addAction(signature_action)
        
        # 帮助菜单
        help_menu = menu_bar.addMenu('帮助')
        
        # 使用教程动作
        tutorial_action = QAction('使用教程', self)
        tutorial_action.triggered.connect(self.show_tutorial)
        help_menu.addAction(tutorial_action)
        
        # 关于动作
        about_action = QAction('关于', self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
        
        # 反馈菜单
        feedback_menu = menu_bar.addMenu('反馈')
        
        # 提交反馈动作
        submit_feedback_action = QAction('提交反馈', self)
        submit_feedback_action.triggered.connect(self.submit_feedback)
        feedback_menu.addAction(submit_feedback_action)
        
        # 查看日志动作
        view_log_action = QAction('查看错误日志', self)
        view_log_action.triggered.connect(self.view_log)
        feedback_menu.addAction(view_log_action)
    
    def connect_signals_slots(self):
        # 连接视图信号到主控制器
        if hasattr(self.employee_view, 'add_employee_signal'):
            self.employee_view.add_employee_signal.connect(self.main_controller.add_employee)
        if hasattr(self.employee_view, 'update_employee_signal'):
            self.employee_view.update_employee_signal.connect(self.main_controller.update_employee)
        if hasattr(self.employee_view, 'delete_employee_signal'):
            self.employee_view.delete_employee_signal.connect(self.main_controller.delete_employee)
        if hasattr(self.employee_view, 'load_data_signal'):
            self.employee_view.load_data_signal.connect(self.main_controller.load_employee_data)
    
    def initialize_data(self):
        try:
            # 尝试加载已有的Excel数据
            if self.config_manager.get('last_open_file'):
                file_path = self.config_manager.get('last_open_file')
                if os.path.exists(file_path):
                    self.excel_manager.open_file(file_path)
                    self.main_controller.load_employee_data()
                    self.main_controller.load_salary_data()
                    self.main_controller.load_signature_data()
            else:
                # 初始化默认数据
                self.main_controller.initialize_default_data()
        except Exception as e:
            logger.error(f"初始化数据失败: {str(e)}")
            QMessageBox.critical(self, "错误", f"初始化数据失败: {str(e)}")
    
    def import_data(self):
        try:
            file_path, _ = QFileDialog.getOpenFileName(
                self, "导入Excel文件", "", "Excel Files (*.xlsx *.xls)")
            if file_path:
                self.excel_manager.open_file(file_path)
                self.main_controller.load_employee_data()
                self.main_controller.load_salary_data()
                self.main_controller.load_signature_data()
                self.config_manager.set('last_open_file', file_path)
                QMessageBox.information(self, "成功", "数据导入成功")
        except Exception as e:
            logger.error(f"导入数据失败: {str(e)}")
            QMessageBox.critical(self, "错误", f"导入数据失败: {str(e)}")
    
    def export_data(self):
        try:
            file_path, _ = QFileDialog.getSaveFileName(
                self, "导出Excel文件", "", "Excel Files (*.xlsx)")
            if file_path:
                self.excel_manager.save_file(file_path)
                QMessageBox.information(self, "成功", "数据导出成功")
        except Exception as e:
            logger.error(f"导出数据失败: {str(e)}")
            QMessageBox.critical(self, "错误", f"导出数据失败: {str(e)}")
    
    def show_tutorial(self):
        # 显示帮助视图
        self.central_widget.addTab(self.help_view, '使用教程')
        self.central_widget.setCurrentWidget(self.help_view)
    
    def show_about(self):
        # 使用自定义的关于对话框
        QMessageBox.about(
            self, '关于', 
            '棉纺织厂员工管理与工资核算系统 v1.0.0\n\n' 
            '功能特点：\n' 
            '- 员工信息管理\n' 
            '- 工资自动核算\n' 
            '- 签字表生成\n' 
            '- 数据导入导出\n' 
            '- 错误日志记录\n\n' 
            '© 2024 棉纺织厂员工管理与工资核算系统'
        )
    
    def submit_feedback(self):
        # 显示反馈视图
        self.central_widget.addTab(self.feedback_view, '意见反馈')
        self.central_widget.setCurrentWidget(self.feedback_view)
    
    def view_log(self):
        # 查看日志
        try:
            log_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'logs', 'app.log')
            if os.path.exists(log_file):
                os.startfile(log_file)
            else:
                QMessageBox.information(self, "提示", "日志文件不存在")
        except Exception as e:
            logger.error(f"查看日志失败: {str(e)}")
            QMessageBox.critical(self, "错误", f"查看日志失败: {str(e)}")
    
    def closeEvent(self, event):
        # 保存窗口大小配置
        if hasattr(self.config_manager, 'set_window_size'):
            size = [self.width(), self.height()]
            self.config_manager.set_window_size(size)
        
        # 关闭前保存配置
        self.config_manager.save()
        
        # 确认关闭
        reply = QMessageBox.question(
            self, '确认关闭', 
            '确定要关闭棉纺织厂员工管理与工资核算系统吗？',
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            logger.info("程序关闭")
            event.accept()
        else:
            event.ignore()

def main():
    """主函数"""
    # 确保中文显示正常
    import matplotlib
    matplotlib.use('Agg')  # 使用非交互式后端
    
    # 创建应用程序实例
    app = QApplication(sys.argv)
    
    # 设置应用程序样式
    app.setStyle('Fusion')
    
    # 创建主窗口
    window = MainWindow()
    window.show()
    
    logger.info("棉纺织厂员工管理与工资核算系统启动成功")
    
    # 运行应用程序
    sys.exit(app.exec_())

if __name__ == '__main__':
    # 捕获所有异常
    def exception_hook(exctype, value, traceback):
        logging.error("未捕获的异常", exc_info=(exctype, value, traceback))
        sys.__excepthook__(exctype, value, traceback)
    
    sys.excepthook = exception_hook
    
    try:
        main()
    except Exception as e:
        logger.critical(f"程序启动失败: {str(e)}", exc_info=True)
        QMessageBox.critical(None, "启动失败", f"程序启动失败: {str(e)}")
        sys.exit(1)