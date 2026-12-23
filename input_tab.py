import csv

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QComboBox,
                             QLineEdit, QPushButton, QLabel, QMessageBox,
                             QFileDialog)

from database import session, Record, FERTILIZERS

class InputTab(QWidget):
    def __init__(self):
        super().__init__()
        lay = QVBoxLayout(self)

        self.fert = QComboBox()
        self.fert.addItems(FERTILIZERS)
        self.fert.currentTextChanged.connect(self._fill_norm)
        self.year     = QLineEdit()
        self.year.setPlaceholderText('Год')
        self.area     = QLineEdit()
        self.area.setPlaceholderText('Площадь, га')
        self.norm     = QLineEdit()
        self.norm.setPlaceholderText('Норма внесения, кг/га')
        self.increase = QLineEdit()
        self.increase.setPlaceholderText('Прирост урожайности, %')
        self.need_result = QLabel('Общая потребность: —')
        self.cost_result = QLabel('Стоимость удобрений: —')

        for lbl, w in [('Тип удобрения:', self.fert), ('Год:', self.year),
                       ('Площадь:', self.area), ('Норма:', self.norm),
                       ('Прирост:', self.increase)]:
            row = QHBoxLayout()
            row.addWidget(QLabel(lbl))
            row.addWidget(w)
            lay.addLayout(row)

        b1 = QPushButton('Общая потребность')
        b1.clicked.connect(self.calc_need)
        b2 = QPushButton('Стоимость удобрений')
        b2.clicked.connect(self.calc_cost)
        b3 = QPushButton('Сохранить в БД')
        b3.clicked.connect(self.save)
        b4 = QPushButton('Экспорт в CSV')
        b4.clicked.connect(self.export_csv)
        for w in (self.need_result, self.cost_result, b1, b2, b3, b4):
            lay.addWidget(w)
        lay.addStretch()

    def _fill_norm(self, name):
        if name in FERTILIZERS:
            self.norm.setText(str(FERTILIZERS[name][0]))

    def _values(self):
        try:
            area = float(self.area.text())
            norm = float(self.norm.text())
            inc  = float(self.increase.text())
        except ValueError:
            return None
        if area <= 0 or norm <= 0:
            return None
        need = area * norm * (1 + inc / 100)
        price = FERTILIZERS[self.fert.currentText()][1]
        return area, norm, inc, need, need * price

    def calc_need(self):
        v = self._values()
        if v is None:
            QMessageBox.warning(self, 'Ошибка', 'Заполните числовые поля корректно')
        else:
            self.need_result.setText(f'Общая потребность: {v[3]:.2f} кг')

    def calc_cost(self):
        v = self._values()
        if v is None:
            QMessageBox.warning(self, 'Ошибка', 'Заполните числовые поля корректно')
        else:
            self.cost_result.setText(f'Стоимость удобрений: {v[4]:.2f} руб')

    def save(self):
        v = self._values()
        if v is None or not self.year.text().isdigit():
            QMessageBox.warning(self, 'Ошибка', 'Заполните все поля корректно')
            return
        area, norm, inc, need, cost = v
        session.add(Record(fert=self.fert.currentText(),
                           year=int(self.year.text()),
                           area=area,
                           norm=norm,
                           increase=inc,
                           need=need,
                           cost=cost))
        session.commit()
        QMessageBox.information(self, 'Готово', 'Запись сохранена')
        self.need_result.setText('Общая потребность: —')
        self.cost_result.setText('Стоимость удобрений: —')
        for e in (self.year, self.area, self.norm, self.increase):
            e.clear()

    def export_csv(self):
        v = self._values()
        if v is None:
            QMessageBox.warning(self, 'Ошибка', 'Заполните числовые поля корректно')
            return

        path, _ = QFileDialog.getSaveFileName(self, 'Сохранить расчёт',
                                              'расчёт.csv', 'CSV (*.csv)')
        if not path:
            return
        area, norm, inc, need, cost = v

        with open(path, 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.writer(f, delimiter=';')
            writer.writerow(['Тип удобрения', 'Год', 'Площадь, га',
                             'Норма, кг/га', 'Прирост, %',
                             'Потребность, кг', 'Стоимость, руб'])
            writer.writerow([self.fert.currentText(), self.year.text() or '—',
                             area, norm, inc, round(need, 2), round(cost, 2)])
        QMessageBox.information(self, 'Готово', f'Расчёт сохранён в файл:\n{path}')