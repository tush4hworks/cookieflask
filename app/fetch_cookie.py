import datetime
import logging
import os
import shutil
import uuid

from collections import namedtuple
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

finder = namedtuple('finder', ['findby', 'value'])
_ttf = 30

def get_cookie(baseurl, username, password, username_finder, password_finder, button_finder, account_owner_finder, cookie_filter=None):
    driver = None
    # create a truly unique temp directory for Chrome user data
    user_data_dir = f"/tmp/chrome-user-data-{uuid.uuid4()}"
    try:
        # ensure the dir exists
        os.makedirs(user_data_dir, exist_ok=True)

        service = Service('/usr/bin/chromedriver')
        chrome_options = webdriver.ChromeOptions()
        chrome_options.binary_location = "/usr/bin/chromium"
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--headless=new')
        chrome_options.add_argument('--disable-dev-shm-usage')
        # add other options as needed

        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.implicitly_wait(20)

        logging.info(f'Opening URL: {baseurl}')
        driver.get(baseurl)

        driver.find_element(getattr(By, username_finder.findby.upper()), username_finder.value).send_keys(username)
        driver.find_element(getattr(By, password_finder.findby.upper()), password_finder.value).send_keys(password)
        driver.find_element(getattr(By, button_finder.findby.upper()), button_finder.value).click()

        if account_owner_finder.findby and account_owner_finder.value:
            accounts = driver.find_elements(getattr(By, account_owner_finder.findby.upper()), account_owner_finder.value)
            if len(accounts) != 1:
                raise Exception(f'Number of accounts with account owner: {account_owner_finder.value} != 1')
            accounts[0].click()

        if cookie_filter:
            c = driver.get_cookie(cookie_filter)
            _start_time = datetime.datetime.now()
            while not c and (datetime.datetime.now() - _start_time).total_seconds() < _ttf:
                c = driver.get_cookie(cookie_filter)
        else:
            c = driver.get_cookies()

        logging.info(f'COOKIE FOUND: {c}')
        return c

    except Exception as e:
        logging.exception(e)
        raise

    finally:
        if driver:
            driver.quit()
        # clean up user data dir after quitting Chrome to avoid locks
        shutil.rmtree(user_data_dir, ignore_errors=True)


if __name__ == "__main__":
    get_cookie("https://cldre2e.oktapreview.com/home/cldre2e_e2einteropint_1/0oapydexup6NUcv5u0h7/alnpydiq94PtilODl0h7",
               "hrt_alpha101","P@ssW0rd123",username_finder=finder('name', 'username'),password_finder=finder('name', 'password'),
               button_finder=finder('xpath', '//*[@type="submit"]'),account_owner_finder=finder(None, None),cookie_filter="cdp-session-token")