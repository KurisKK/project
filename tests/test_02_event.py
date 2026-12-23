from PyQt5.QtWidgets import QMessageBox, QPushButton

from input_tab import InputTab

def test_click_calc_need_shows_warning(monkeypatch):
    warnings = []
    monkeypatch.setattr(QMessageBox, 'warning',
                        lambda *a, **kw: warnings.append(a))
    tab = InputTab()
    for btn in tab.findChildren(QPushButton):
        if 'Общая потребность' in btn.text():
            btn.click()
            break
    assert len(warnings) == 1