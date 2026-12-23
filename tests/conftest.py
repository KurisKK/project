import os

import pytest
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
from PyQt5.QtWidgets import QApplication
@pytest.fixture(scope='session', autouse=True)
def qapp():
    return QApplication.instance() or QApplication([])
@pytest.fixture(autouse=True)
def clean_db(monkeypatch):
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker
    import database, input_tab, chart_tab
    engine = create_engine('sqlite:///:memory:')
    database.Base.metadata.create_all(engine)
    sess = sessionmaker(bind=engine)()
    for mod in (database, input_tab, chart_tab):
        monkeypatch.setattr(mod, 'session', sess)
    yield sess
    sess.close()