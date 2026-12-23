import sys

from PyQt5.QtWidgets import QApplication, QMainWindow, QTabWidget, QLabel
from PyQt5.QtCore import Qt
from chart_tab import ChartTab
from input_tab import InputTab

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Расчёт эффективности удобрений')
        self.resize(800, 600)
        tabs = QTabWidget()
        tabs.addTab(InputTab(), 'Ввод данных')
        tabs.addTab(ChartTab(), 'Диаграмма')
        self.setCentralWidget(tabs)

        self.name_label = QLabel("Разработчик: Кащенко К.В.")
        self.name_label.setAlignment(Qt.AlignCenter)
        self.statusBar().addPermanentWidget(self.name_label)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = MainWindow()
    w.show()
    sys.exit(app.exec_())
