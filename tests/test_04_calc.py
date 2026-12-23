from input_tab import InputTab
def test_calc_shows_result_in_label():
    tab = InputTab()
    tab.area.setText('10')
    tab.norm.setText('120')
    tab.increase.setText('20')
    tab.calc_cost()
    assert '64800.00' in tab.cost_result.text()