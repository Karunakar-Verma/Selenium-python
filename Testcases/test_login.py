import configparser
import time
import os
from hrm_frame.Pages.LoginPage import LoginPage




def test_valid_login(setup, log):

    driver = setup
    config = configparser.ConfigParser()

    config_path = os.path.join(os.path.dirname(__file__), "../configuration/config.ini")
    config.read(config_path)

    url = config.get("common", "base_url")
    username = config.get("common", "username")
    password = config.get("common", "password")

    log.info("Visiting OrangeHRM site")
    driver.get(url)
    time.sleep(4)

    login_page = LoginPage(driver)

    log.info("Entering username")
    login_page.enter_username(username)

    log.info("Entering password")
    login_page.enter_password(password)

    log.info("Clicking login button")
    login_page.click_login()

    # assert "dashboard" in driver.current_url.lower()

    # screenshot in case of fail
    path = os.path.join(os.path.dirname(__file__),"../Screenshots")
    os.makedirs(path, exist_ok=True)

    imagefile = os.path.join(path, "loginFailed.png")

    if "dashboard" not in driver.current_url.lower():
        time.sleep(2)
        driver.save_screenshot(imagefile)