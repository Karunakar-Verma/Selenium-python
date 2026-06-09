import configparser
from selenium import webdriver
import os

def selectbrowser():

    config = configparser.ConfigParser()


    config_path = os.path.join(os.path.dirname(__file__), "../configuration/config.ini")
    config.read(config_path)

    browser = config.get("common", "browser").lower()

    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser == "edge":
        driver = webdriver.Edge()
    else:
        raise Exception(f"Browser {browser} not supported!")

    driver.maximize_window()
    return driver