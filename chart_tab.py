from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QComboBox,
                             QPushButton, QLabel)
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from database import session, Record, FERTILIZERS

class ChartTab(QWidget):
    def __init__(self):
        super().__init__()
        lay = QVBoxLayout(self)
        flt = QHBoxLayout()

        self.f_fert = QComboBox()
        self.f_fert.addItem('Все')
        self.f_fert.addItems(FERTILIZERS)

        self.f_year = QComboBox()
        self._reload_years()

        btn = QPushButton('Показать диаграмму')
        btn.clicked.connect(self.draw)
        for w in (QLabel('Тип удобрения:'), self.f_fert,
                  QLabel('Год:'), self.f_year, btn):
            flt.addWidget(w)
        lay.addLayout(flt)

        self.figure = Figure(figsize=(6, 4))
        self.canvas = FigureCanvas(self.figure)
        lay.addWidget(self.canvas)

        self.canvas.mpl_connect('button_press_event', self.on_click)
        self.canvas.mpl_connect('motion_notify_event', self.on_move)

    def _reload_years(self):
        years = sorted({r.year for r in session.query(Record).all()})
        self.f_year.clear()
        self.f_year.addItem('Все')
        for y in years:
            self.f_year.addItem(str(y))

    def draw(self):
        self._reload_years()
        q = session.query(Record)
        if self.f_fert.currentText() != 'Все':
            q = q.filter(Record.fert == self.f_fert.currentText())
        if self.f_year.currentText() != 'Все':
            q = q.filter(Record.year == int(self.f_year.currentText()))
        rows = q.order_by(Record.year, Record.fert).all()

        self.figure.clear()
        ax = self.figure.add_subplot(111)
        if not rows:
            ax.text(0.5, 0.5, 'Нет данных', ha='center', va='center')
        else:
            labels = [f'{r.fert}\n{r.year}' for r in rows]
            plan = [r.area * r.norm for r in rows]
            fact = [r.need for r in rows]
            x = range(len(rows))
            b1 = ax.bar([i - 0.2 for i in x], plan, width=0.4,
                        color='#4a90d9', label='План')
            b2 = ax.bar([i + 0.2 for i in x], fact, width=0.4,
                        color='#e07b39', label='Факт')
            ax.set_xticks(list(x))
            ax.set_xticklabels(labels, rotation=45, ha='right', fontsize=8)
            ax.set_ylabel('Потребность, кг')
            ax.set_title('Потребность в удобрениях: факт vs план')
            ax.legend()
            ax.grid(axis='y', alpha=0.3)
            self._bars = list(b1) + list(b2)
            self._rows = [r for r in rows for _ in range(2)]
        self.canvas.draw()

    def on_click(self, event):
        if event.inaxes and hasattr(self, '_bars'):
            for bar, row in zip(self._bars, self._rows):
                if bar.contains(event)[0]:

                    self.window().setWindowTitle(
                        f'{row.fert} {row.year}: потребность {row.need:.2f} кг, '
                        f'стоимость {row.cost:.2f} руб')
                    break

    def on_move(self, event):
        if event.inaxes and hasattr(self, '_bars'):
            over = any(bar.contains(event)[0] for bar in self._bars)
            self.canvas.setCursor(Qt.PointingHandCursor if over else Qt.ArrowCursor)