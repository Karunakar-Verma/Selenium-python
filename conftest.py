from hrm_frame.utilities.browserFactory import selectbrowser
from hrm_frame.utilities.customLogger import customlogger
import pytest

@pytest.fixture()
def log():
    return customlogger()

@pytest.fixture()
def setup():
    driver = selectbrowser()
    yield driver
    driver.quit()