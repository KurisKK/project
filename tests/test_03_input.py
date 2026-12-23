from PyQt5.QtWidgets import QMessageBox

import database
from input_tab import InputTab
def test_save_writes_record(monkeypatch):
    monkeypatch.setattr(QMessageBox, 'information', lambda *a, **kw: None)
    tab = InputTab()
    tab.fert.setCurrentText('Азотные')
    tab.year.setText('2024')
    tab.area.setText('10')
    tab.norm.setText('120')
    tab.increase.setText('20')
    tab.save()
    records = database.session.query(database.Record).all()
    assert len(records) == 1
    assert records[0].fert == 'Азотные'
    assert records[0].year == 2024
    assert records[0].need == 1440
    assert records[0].cost == 64800