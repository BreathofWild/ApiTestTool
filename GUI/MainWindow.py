import json
import sys
import logging
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton,
                            QLabel, QPlainTextEdit, QMessageBox, QSplitter)
from PyQt5.QtCore import Qt, pyqtSignal, QObject
from PyQt5.QtGui import QFont, QTextCursor
from GuiController import GuiController


# 自定义日志处理器，用于将日志输出到Qt界面
class QTextEditLogger(logging.Handler):
    def __init__(self, text_edit):
        super().__init__()
        self.text_edit = text_edit
        # 设置日志格式
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        self.setFormatter(formatter)

    def emit(self, record):
        msg = self.format(record)
        # 在主线程中更新UI
        self.text_edit.append_log(msg)


# 带日志功能的文本编辑框
class LogTextEdit(QPlainTextEdit):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setReadOnly(True)
        self.setLineWrapMode(QPlainTextEdit.WidgetWidth)
        # 使用等宽字体，便于日志阅读
        font = QFont("Consolas", 9)
        self.setFont(font)

    def append_log(self, text):
        """追加日志并自动滚动到底部"""
        self.appendPlainText(text)
        # 自动滚动到底部
        cursor = self.textCursor()
        cursor.movePosition(QTextCursor.End)
        self.setTextCursor(cursor)
        self.ensureCursorVisible()


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("接口安全测试工具1")
        self.resize(800, 600)  # 设置窗口大小
        # 初始化日志系统
        self.init_logging()
        # 创建UI
        self.init_ui()



    def init_logging(self):
        """初始化日志系统，同时输出到界面和控制台"""
        self.logger = logging.getLogger()
        self.logger.setLevel(logging.DEBUG)

        # 移除已有的处理器，避免重复输出
        if self.logger.hasHandlers():
            self.logger.handlers.clear()

        # 添加控制台输出
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.DEBUG)

        # 设置日志格式
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        console_handler.setFormatter(formatter)

        self.logger.addHandler(console_handler)
        self.logger.info("日志系统初始化完成")
    def save_json_to_memory(self,json_text):
        if not json_text:
            QMessageBox.warning(self, "警告", "请输入JSON内容后再提交！")
            return

        try:
            # 解析JSON文本
            parsed_json = json.loads(json_text)
            # 保存到内存变量
            self.stored_json = parsed_json
            #QMessageBox.information(self, "成功", "JSON数据已成功保存到内存！")

            # 可以在这里添加进一步处理，比如打印到控制台查看
            print("已保存的JSON数据:")
            print(json.dumps(self.stored_json, indent=2, ensure_ascii=False))

        except json.JSONDecodeError as e:
            QMessageBox.critical(self, "JSON解析错误",
                                 f"输入的内容不是有效的JSON格式:\n{str(e)}")
        except Exception as e:
            QMessageBox.critical(self, "错误", f"保存失败:\n{str(e)}")
    def init_ui(self):
        # 创建主布局
        main_layout = QVBoxLayout()

        # 创建输入区域和日志区域的分割器
        splitter = QSplitter(Qt.Vertical)

        # 创建输入区域控件
        input_widget = QWidget()
        input_layout = QVBoxLayout(input_widget)

        # URL输入部分
        self.label = QLabel('请输入接口URL:')
        self.input_box = QLineEdit()
        self.input_box.setPlaceholderText("例如: http://api.example.com/test")

        # JSON输入部分
        self.label2 = QLabel('请输入需要测试的JSON内容:')
        self.textEdit = QPlainTextEdit()
        self.textEdit.setLineWrapMode(QPlainTextEdit.WidgetWidth)
        self.textEdit.setPlaceholderText("例如:\n{\n  \"username\": \"test\",\n  \"password\": \"123456\"\n}")

        # 提交按钮
        self.button = QPushButton("提交测试")
        self.button.setStyleSheet("padding: 8px; font-size: 14px;")

        # 添加输入控件到布局
        input_layout.addWidget(self.label)
        input_layout.addWidget(self.input_box)
        input_layout.addWidget(self.label2)
        input_layout.addWidget(self.textEdit)
        input_layout.addWidget(self.button)

        # 创建日志区域
        log_widget = QWidget()
        log_layout = QVBoxLayout(log_widget)
        log_label = QLabel('测试日志:')
        self.log_text_edit = LogTextEdit()

        # 添加日志控件到布局
        log_layout.addWidget(log_label)
        log_layout.addWidget(self.log_text_edit)

        # 将输入区域和日志区域添加到分割器
        splitter.addWidget(input_widget)
        splitter.addWidget(log_widget)
        # 设置初始大小比例
        splitter.setSizes([300, 300])

        # 将分割器添加到主布局
        main_layout.addWidget(splitter)
        self.setLayout(main_layout)

        # 绑定按钮点击事件
        self.button.clicked.connect(self.on_button_click)

        # 添加日志处理器到日志系统
        self.log_handler = QTextEditLogger(self.log_text_edit)
        self.log_handler.setLevel(logging.DEBUG)
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        self.log_handler.setFormatter(formatter)
        self.logger.addHandler(self.log_handler)

    def save_json_to_memory(self, json_text):
        """解析JSON并保存到内存，同时记录日志"""
        if not json_text:
            QMessageBox.warning(self, "警告", "请输入JSON内容后再提交！")
            self.logger.warning("用户未输入JSON内容就尝试提交")
            return False

        try:
            # 解析JSON文本
            parsed_json = json.loads(json_text)
            # 保存到内存变量
            self.stored_json = parsed_json
            self.logger.info("JSON数据已成功解析并保存到内存")
            self.logger.debug(f"解析后的JSON数据: {json.dumps(self.stored_json, indent=2, ensure_ascii=False)}")
            return True

        except json.JSONDecodeError as e:
            error_msg = f"输入的内容不是有效的JSON格式: {str(e)}"
            QMessageBox.critical(self, "JSON解析错误", error_msg)
            self.logger.error(error_msg)
        except Exception as e:
            error_msg = f"保存JSON失败: {str(e)}"
            QMessageBox.critical(self, "错误", error_msg)
            self.logger.error(error_msg)
        return False

    def on_button_click(self):
        """按钮点击事件处理函数，添加详细日志记录"""
        url = self.input_box.text().strip()
        json_text = self.textEdit.toPlainText().strip()

        self.logger.info("用户点击了提交按钮，开始处理请求")

        # 验证URL
        if not url:
            QMessageBox.warning(self, "警告", "请输入接口URL！")
            self.logger.warning("用户未输入URL就尝试提交")
            return

        self.logger.info(f"获取到的URL: {url}")

        # 验证并保存JSON
        if not self.save_json_to_memory(json_text):
            self.logger.warning("JSON处理失败，终止请求")
            return

        try:
            self.logger.info("开始创建GuiController实例")
            guiController = GuiController(url=url, json_text=json_text)

            self.logger.info("调用sendRequest()方法发送请求")
            result = guiController.sendRequest()

            if result:
                self.logger.info("请求处理完成，获得返回结果")
                self.logger.debug(f"请求结果: {result}")
                QMessageBox.information(self, "成功", "请求已成功发送并处理")
            else:
                self.logger.warning("请求处理完成，但未获得有效结果")

        except Exception as e:
            error_msg = f"处理请求时发生错误: {str(e)}"
            QMessageBox.critical(self, "处理错误", error_msg)
            self.logger.error(error_msg, exc_info=True)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
