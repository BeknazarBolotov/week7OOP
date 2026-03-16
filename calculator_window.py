import sys
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt
from calculator_model import Calculator


class CalculatorWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.calculator = Calculator()

        self.setWindowTitle("Calculator")
        self.setFixedSize(300,400)

        self.create_ui()

    def create_ui(self):

        layout = QVBoxLayout()

        # Input field
        self.input = QLineEdit()
        self.input.setAlignment(Qt.AlignRight)
        self.input.setReadOnly(True)
        self.input.setStyleSheet("font-size:24px;height:40px;")

        layout.addWidget(self.input)

        grid = QGridLayout()

        buttons = [
            ("7",0,0),("8",0,1),("9",0,2),("/",0,3),
            ("4",1,0),("5",1,1),("6",1,2),("*",1,3),
            ("1",2,0),("2",2,1),("3",2,2),("-",2,3),
            ("0",3,0),(".",3,1),("+",3,2),("=",3,3),
        ]

        for text,row,col in buttons:

            button = QPushButton(text)
            button.setFixedSize(60,60)
            button.clicked.connect(lambda checked, t=text: self.button_clicked(t))

            grid.addWidget(button,row,col)

        layout.addLayout(grid)

        clear_button = QPushButton("C")
        clear_button.clicked.connect(self.clear)

        layout.addWidget(clear_button)

        self.setLayout(layout)

    def button_clicked(self, char):

        if char == "=":

            result = self.calculator.calculate()

            self.input.setText(str(result))

        else:

            self.calculator.add_to_expression(char)
            self.input.setText(self.calculator.get_expression())

    def clear(self):

        self.calculator.clear_expression()
        self.input.clear()