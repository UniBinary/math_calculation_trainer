import sys
import random
import time
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *

class EquationSolver(QWidget):
    """解方程练习界面"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent_window = parent
        self.current_problem = 0
        self.total_problems = 10
        self.problems = []
        self.answers = []
        self.user_answers = []
        self.start_times = []
        self.times_taken = []
        self.unknown = 'x'
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        
        # 标题
        title = QLabel("解方程练习")
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #2C3E50; margin: 20px;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # 问题显示区域
        self.problem_label = QLabel("点击'开始练习'按钮开始")
        self.problem_label.setStyleSheet("font-size: 36px; margin: 40px;")
        self.problem_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.problem_label)
        
        # 输入区域
        input_layout = QHBoxLayout()
        input_layout.addStretch()
        
        eq_label = QLabel(f"{self.unknown} =")
        eq_label.setStyleSheet("font-size: 24px;")
        input_layout.addWidget(eq_label)
        
        self.answer_input = QLineEdit()
        self.answer_input.setStyleSheet("font-size: 24px; width: 200px;")
        self.answer_input.returnPressed.connect(self.check_answer)
        input_layout.addWidget(self.answer_input)
        
        input_layout.addStretch()
        layout.addLayout(input_layout)
        
        # 按钮
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        
        self.start_btn = QPushButton("开始练习")
        self.start_btn.clicked.connect(self.start_practice)
        self.start_btn.setStyleSheet("font-size: 18px; padding: 12px 24px;")
        button_layout.addWidget(self.start_btn)
        
        self.confirm_btn = QPushButton("确认")
        self.confirm_btn.clicked.connect(self.check_answer)
        self.confirm_btn.setStyleSheet("font-size: 18px; padding: 12px 24px;")
        self.confirm_btn.setEnabled(False)
        button_layout.addWidget(self.confirm_btn)
        
        button_layout.addStretch()
        layout.addLayout(button_layout)
        
        # 进度显示
        self.progress_label = QLabel("")
        self.progress_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.progress_label)
        
        layout.addStretch()
        self.setLayout(layout)
    
    def start_practice(self):
        # 获取题目数量设置
        if hasattr(self.parent_window, 'settings_widget'):
            self.total_problems = self.parent_window.settings_widget.eq_count_spinbox.value()
        
        self.current_problem = 0
        self.problems = []
        self.answers = []
        self.user_answers = []
        self.start_times = []
        self.times_taken = []
        
        # 生成题目
        for _ in range(self.total_problems):
            equation, answer = self.generate_equation()
            self.problems.append(equation)
            self.answers.append(answer)
        
        # 更新界面
        self.start_btn.setEnabled(False)
        self.confirm_btn.setEnabled(True)
        self.answer_input.setEnabled(True)
        self.answer_input.clear()
        self.answer_input.setFocus()
        
        self.show_next_problem()
    
    def generate_equation(self):
        """生成一元一次方程"""
        # 随机生成系数
        a = random.randint(1, 10)
        b = random.randint(-20, 20)
        c = random.randint(1, 10)
        d = random.randint(-20, 20)
        
        # 随机选择方程形式
        form = random.choice([1, 2, 3])
        
        if form == 1:  # a(x + b) = c
            equation = f"{a}({self.unknown} + {b}) = {c}"
            answer = (c / a) - b
        elif form == 2:  # ax + b = c
            equation = f"{a}{self.unknown} + {b} = {c}"
            answer = (c - b) / a
        else:  # a(bx + c) = d
            equation = f"{a}({b}{self.unknown} + {c}) = {d}"
            answer = (d / a - c) / b
        
        # 简化方程显示
        equation = equation.replace("+ -", "- ")
        equation = equation.replace("1" + self.unknown, self.unknown)
        
        return equation, round(answer, 2)
    
    def show_next_problem(self):
        if self.current_problem < self.total_problems:
            self.problem_label.setText(self.problems[self.current_problem])
            self.progress_label.setText(f"进度: {self.current_problem + 1}/{self.total_problems}")
            self.answer_input.clear()
            self.start_times.append(time.time())
        else:
            self.show_results()
    
    def check_answer(self):
        if not self.answer_input.text():
            return
            
        try:
            user_answer = float(self.answer_input.text())
            current_time = time.time()
            time_taken = current_time - self.start_times[self.current_problem]
            self.times_taken.append(round(time_taken, 2))
            self.user_answers.append(user_answer)
            
            self.current_problem += 1
            if self.current_problem < self.total_problems:
                self.show_next_problem()
            else:
                self.show_results()
        except ValueError:
            QMessageBox.warning(self, "输入错误", "请输入有效的数字！")
    
    def show_results(self):
        result_text = "练习结果:\n\n"
        correct_count = 0
        
        for i in range(self.total_problems):
            is_correct = abs(self.user_answers[i] - self.answers[i]) < 0.01
            if is_correct:
                correct_count += 1
                result_text += f"✓ 第{i+1}题: 你的答案: {self.user_answers[i]}, 正确答案: {self.answers[i]}, 用时: {self.times_taken[i]}秒\n"
            else:
                result_text += f"✗ 第{i+1}题: 你的答案: {self.user_answers[i]}, 正确答案: {self.answers[i]}, 用时: {self.times_taken[i]}秒\n"
        
        result_text += f"\n正确率: {correct_count}/{self.total_problems} ({correct_count/self.total_problems*100:.1f}%)"
        
        # 显示结果
        result_dialog = QDialog(self)
        result_dialog.setWindowTitle("练习结果")
        result_dialog.setFixedSize(500, 400)
        
        layout = QVBoxLayout()
        
        text_edit = QTextEdit()
        text_edit.setText(result_text)
        text_edit.setReadOnly(True)
        layout.addWidget(text_edit)
        
        # 按钮
        btn_layout = QHBoxLayout()
        restart_btn = QPushButton("重新开始")
        restart_btn.clicked.connect(lambda: self.restart_practice(result_dialog))
        btn_layout.addWidget(restart_btn)
        
        finish_btn = QPushButton("完成")
        finish_btn.clicked.connect(lambda: self.finish_practice(result_dialog))
        btn_layout.addWidget(finish_btn)
        
        layout.addLayout(btn_layout)
        result_dialog.setLayout(layout)
        result_dialog.exec_()
    
    def restart_practice(self, dialog):
        dialog.close()
        self.start_practice()
    
    def finish_practice(self, dialog):
        dialog.close()
        self.start_btn.setEnabled(True)
        self.confirm_btn.setEnabled(False)
        self.problem_label.setText("点击'开始练习'按钮开始")
        self.progress_label.setText("")
        self.answer_input.clear()
        self.answer_input.setEnabled(False)

class Calculator(QWidget):
    """计算练习界面"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent_window = parent
        self.current_problem = 0
        self.total_problems = 10
        self.problems = []
        self.answers = []
        self.user_answers = []
        self.start_times = []
        self.times_taken = []
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout()
        
        # 标题
        title = QLabel("计算练习")
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #2C3E50; margin: 20px;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # 问题显示区域
        self.problem_label = QLabel("点击'开始练习'按钮开始")
        self.problem_label.setStyleSheet("font-size: 36px; margin: 40px;")
        self.problem_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.problem_label)
        
        # 输入区域
        input_layout = QHBoxLayout()
        input_layout.addStretch()
        
        eq_label = QLabel("结果 =")
        eq_label.setStyleSheet("font-size: 24px;")
        input_layout.addWidget(eq_label)
        
        self.answer_input = QLineEdit()
        self.answer_input.setStyleSheet("font-size: 24px; width: 200px;")
        self.answer_input.returnPressed.connect(self.check_answer)
        input_layout.addWidget(self.answer_input)
        
        input_layout.addStretch()
        layout.addLayout(input_layout)
        
        # 按钮
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        
        self.start_btn = QPushButton("开始练习")
        self.start_btn.clicked.connect(self.start_practice)
        self.start_btn.setStyleSheet("font-size: 18px; padding: 12px 24px;")
        button_layout.addWidget(self.start_btn)
        
        self.confirm_btn = QPushButton("确认")
        self.confirm_btn.clicked.connect(self.check_answer)
        self.confirm_btn.setStyleSheet("font-size: 18px; padding: 12px 24px;")
        self.confirm_btn.setEnabled(False)
        button_layout.addWidget(self.confirm_btn)
        
        button_layout.addStretch()
        layout.addLayout(button_layout)
        
        # 进度显示
        self.progress_label = QLabel("")
        self.progress_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.progress_label)
        
        layout.addStretch()
        self.setLayout(layout)
    
    def start_practice(self):
        # 获取题目数量设置
        if hasattr(self.parent_window, 'settings_widget'):
            self.total_problems = self.parent_window.settings_widget.calc_count_spinbox.value()
        
        self.current_problem = 0
        self.problems = []
        self.answers = []
        self.user_answers = []
        self.start_times = []
        self.times_taken = []
        
        # 生成题目
        for _ in range(self.total_problems):
            problem, answer = self.generate_problem()
            self.problems.append(problem)
            self.answers.append(answer)
        
        # 更新界面
        self.start_btn.setEnabled(False)
        self.confirm_btn.setEnabled(True)
        self.answer_input.setEnabled(True)
        self.answer_input.clear()
        self.answer_input.setFocus()
        
        self.show_next_problem()
    
    def generate_problem(self):
        """生成计算题"""
        # 随机生成运算类型
        op_type = random.choice(['add_sub', 'mult_div', 'mixed'])
        
        if op_type == 'add_sub':
            a = random.randint(-50, 50)
            b = random.randint(-50, 50)
            op = random.choice(['+', '-'])
            problem = f"{a} {op} {b}"
            answer = a + b if op == '+' else a - b
            
        elif op_type == 'mult_div':
            a = random.randint(1, 10)
            b = random.randint(1, 10)
            op = random.choice(['×', '÷'])
            if op == '×':
                problem = f"{a} × {b}"
                answer = a * b
            else:
                problem = f"{a * b} ÷ {a}"
                answer = b
                
        else:  # mixed
            a = random.randint(1, 20)
            b = random.randint(1, 20)
            c = random.randint(1, 10)
            op1 = random.choice(['+', '-'])
            op2 = random.choice(['×', '÷'])
            
            if random.choice([True, False]):
                problem = f"({a} {op1} {b}) {op2} {c}"
                if op1 == '+':
                    temp = a + b
                else:
                    temp = a - b
                
                if op2 == '×':
                    answer = temp * c
                else:
                    if c != 0 and temp % c == 0:
                        answer = temp // c
                    else:
                        answer = temp / c
            else:
                problem = f"{a} {op1} ({b} {op2} {c})"
                if op2 == '×':
                    temp = b * c
                else:
                    if c != 0 and b % c == 0:
                        temp = b // c
                    else:
                        temp = b / c
                
                if op1 == '+':
                    answer = a + temp
                else:
                    answer = a - temp
        
        return problem, round(answer, 2)
    
    def show_next_problem(self):
        if self.current_problem < self.total_problems:
            self.problem_label.setText(self.problems[self.current_problem])
            self.progress_label.setText(f"进度: {self.current_problem + 1}/{self.total_problems}")
            self.answer_input.clear()
            self.start_times.append(time.time())
        else:
            self.show_results()
    
    def check_answer(self):
        if not self.answer_input.text():
            return
            
        try:
            user_answer = float(self.answer_input.text())
            current_time = time.time()
            time_taken = current_time - self.start_times[self.current_problem]
            self.times_taken.append(round(time_taken, 2))
            self.user_answers.append(user_answer)
            
            self.current_problem += 1
            if self.current_problem < self.total_problems:
                self.show_next_problem()
            else:
                self.show_results()
        except ValueError:
            QMessageBox.warning(self, "输入错误", "请输入有效的数字！")
    
    def show_results(self):
        result_text = "练习结果:\n\n"
        correct_count = 0
        
        for i in range(self.total_problems):
            is_correct = abs(self.user_answers[i] - self.answers[i]) < 0.01
            if is_correct:
                correct_count += 1
                result_text += f"✓ 第{i+1}题: 你的答案: {self.user_answers[i]}, 正确答案: {self.answers[i]}, 用时: {self.times_taken[i]}秒\n"
            else:
                result_text += f"✗ 第{i+1}题: 你的答案: {self.user_answers[i]}, 正确答案: {self.answers[i]}, 用时: {self.times_taken[i]}秒\n"
        
        result_text += f"\n正确率: {correct_count}/{self.total_problems} ({correct_count/self.total_problems*100:.1f}%)"
        
        # 显示结果
        result_dialog = QDialog(self)
        result_dialog.setWindowTitle("练习结果")
        result_dialog.setFixedSize(500, 400)
        
        layout = QVBoxLayout()
        
        text_edit = QTextEdit()
        text_edit.setText(result_text)
        text_edit.setReadOnly(True)
        layout.addWidget(text_edit)
        
        # 按钮
        btn_layout = QHBoxLayout()
        restart_btn = QPushButton("重新开始")
        restart_btn.clicked.connect(lambda: self.restart_practice(result_dialog))
        btn_layout.addWidget(restart_btn)
        
        finish_btn = QPushButton("完成")
        finish_btn.clicked.connect(lambda: self.finish_practice(result_dialog))
        btn_layout.addWidget(finish_btn)
        
        layout.addLayout(btn_layout)
        result_dialog.setLayout(layout)
        result_dialog.exec_()
    
    def restart_practice(self, dialog):
        dialog.close()
        self.start_practice()
    
    def finish_practice(self, dialog):
        dialog.close()
        self.start_btn.setEnabled(True)
        self.confirm_btn.setEnabled(False)
        self.problem_label.setText("点击'开始练习'按钮开始")
        self.progress_label.setText("")
        self.answer_input.clear()
        self.answer_input.setEnabled(False)

class SettingsWidget(QWidget):
    """设置界面"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout()
        
        # 标题
        title = QLabel("设置")
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #2C3E50; margin: 20px;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # 解方程设置
        eq_group = QGroupBox("解方程设置")
        eq_layout = QVBoxLayout()
        
        eq_count_layout = QHBoxLayout()
        eq_count_label = QLabel("每次练习题目数量:")
        self.eq_count_spinbox = QSpinBox()
        self.eq_count_spinbox.setRange(1, 50)
        self.eq_count_spinbox.setValue(10)
        eq_count_layout.addWidget(eq_count_label)
        eq_count_layout.addWidget(self.eq_count_spinbox)
        eq_count_layout.addStretch()
        eq_layout.addLayout(eq_count_layout)
        
        eq_group.setLayout(eq_layout)
        layout.addWidget(eq_group)
        
        # 计算设置
        calc_group = QGroupBox("计算设置")
        calc_layout = QVBoxLayout()
        
        calc_count_layout = QHBoxLayout()
        calc_count_label = QLabel("每次练习题目数量:")
        self.calc_count_spinbox = QSpinBox()
        self.calc_count_spinbox.setRange(1, 50)
        self.calc_count_spinbox.setValue(10)
        calc_count_layout.addWidget(calc_count_label)
        calc_count_layout.addWidget(self.calc_count_spinbox)
        calc_count_layout.addStretch()
        calc_layout.addLayout(calc_count_layout)
        
        calc_group.setLayout(calc_layout)
        layout.addWidget(calc_group)
        
        # 保存按钮
        save_btn = QPushButton("保存设置")
        save_btn.clicked.connect(self.save_settings)
        save_btn.setStyleSheet("font-size: 16px; padding: 10px 20px;")
        layout.addWidget(save_btn, alignment=Qt.AlignCenter)
        
        layout.addStretch()
        self.setLayout(layout)
    
    def save_settings(self):
        QMessageBox.information(self, "设置已保存", "设置已成功保存！")

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle("UniBinary数学计算训练程序")
        self.setGeometry(100, 100, 1000, 700)
        
        # 应用样式表
        self.setStyleSheet("""
            QMainWindow { background-color: #F5F5F5; }
            QWidget { font-family: 'Microsoft YaHei'; }
            
            QListWidget { 
                background-color: #2C3E50;
                border: none;
                outline: none;
                color: #ECF0F1;
            }
            
            QListWidget::item { 
                padding: 15px;
                height: 50px;
                border-left: 5px solid transparent;
            }
            
            QListWidget::item:hover { 
                background-color: #34495E; 
            }
            
            QListWidget::item:selected { 
                background-color: #3498DB; 
                color: white;
                border-left: 5px solid #FFFFFF;
            }
            
            QPushButton {
                border-radius: 15px;
                background-color: #3498DB;
                color: white;
                padding: 8px;
            }
            QPushButton:hover { background-color: #2980B9; }
            QLineEdit { border: 2px solid #BDC3C7; border-radius: 10px; padding: 5px; background: white; }
            QGroupBox { 
                border: 2px solid #BDC3C7; 
                border-radius: 10px; 
                margin-top: 10px; 
                padding-top: 10px;
                font-weight: bold;
            }
            QGroupBox::title { subcontrol-origin: margin; padding: 0 10px; }
        """)
        
        # 创建中心窗口
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 主布局
        main_layout = QHBoxLayout(central_widget)
        
        # 左侧边栏
        self.sidebar = QListWidget()
        self.sidebar.setFixedWidth(200)
        menu_items = ["首页", "解方程", "计算", "设置"]
        self.sidebar.addItems(menu_items)
        self.sidebar.setCurrentRow(0)
        self.sidebar.currentRowChanged.connect(self.change_page)
        main_layout.addWidget(self.sidebar)
        
        # 右侧堆叠窗口
        self.stack = QStackedWidget()
        
        # 首页
        self.home_widget = self.create_home_page()
        self.stack.addWidget(self.home_widget)
        
        # 解方程页面
        self.equation_widget = EquationSolver(self)
        self.stack.addWidget(self.equation_widget)
        
        # 计算页面
        self.calculator_widget = Calculator(self)
        self.stack.addWidget(self.calculator_widget)
        
        # 设置页面
        self.settings_widget = SettingsWidget()
        self.stack.addWidget(self.settings_widget)
        
        main_layout.addWidget(self.stack)
        
        # 设置初始页面
        self.change_page(0)
    
    def create_home_page(self):
        widget = QWidget()
        layout = QVBoxLayout()
        
        # 标题
        title = QLabel("UniBinary数学计算训练程序")
        title.setStyleSheet("font-size: 36px; font-weight: bold; color: #2C3E50; margin: 50px;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # 简介
        intro = QLabel("欢迎使用数学计算训练程序！\n\n"
                      "本程序旨在帮助你提高数学计算能力，包含：\n"
                      "• 解一元一次方程练习\n"
                      "• 基础计算练习\n\n"
                      "请在左侧选择相应的功能开始练习。")
        intro.setStyleSheet("font-size: 18px; color: #7F8C8D; margin: 20px; line-height: 1.5;")
        intro.setAlignment(Qt.AlignCenter)
        layout.addWidget(intro)
        
        # 功能说明
        features = QLabel("功能特点：\n"
                         "✓ 随机生成题目\n"
                         "✓ 实时计时\n"
                         "✓ 详细结果分析\n"
                         "✓ 可自定义题目数量")
        features.setStyleSheet("font-size: 16px; color: #27AE60; margin: 30px;")
        features.setAlignment(Qt.AlignCenter)
        layout.addWidget(features)
        
        layout.addStretch()
        widget.setLayout(layout)
        return widget
    
    def change_page(self, index):
        self.stack.setCurrentIndex(index)

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()