from input_tab import InputTab
def test_values_formula():
    tab = InputTab()
    tab.area.setText('10')
    tab.norm.setText('120')
    tab.increase.setText('20')
    v = tab._values()
    assert v[3] == 1440
    assert v[4] == 1440 * 45
def test_values_bad_input_returns_none():
    tab = InputTab()
    tab.area.setText('abc')
    tab.norm.setText('120')
    tab.increase.setText('10')
    assert tab._values() is None