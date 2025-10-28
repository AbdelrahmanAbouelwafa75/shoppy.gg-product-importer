from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import dotenv
import os
import time
import csv
import json
def prepare_driver(url):
    BRAVE_PATH = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
    opts = Options()
    opts.binary_location = BRAVE_PATH
    opts.add_experimental_option("excludeSwitches", ["enable-automation"])
    #opts.add_argument("--headless")
    #opts.add_argument("window-size=1200,1100")
    driver = webdriver.Chrome(options=opts)
    driver.get(url)
    return driver


def save_cookies(driver):
    with open("cookies.json", "w") as f:
        json.dump(driver.get_cookies(), f)

  
def wait_for_ready_element(driver, locator, timeout):
    return WebDriverWait(driver, timeout).until(
        EC.visibility_of_element_located(locator)
    )

driver = prepare_driver("https://shoppy.gg/auth/login/")
wait_for_ready_element(driver,(By.XPATH,'/html/body/div/div[1]/div/div[2]/div[1]/span/div/div/div[1]/div'),10**9)
save_cookies(driver)
print("Login Success! \nCookies Saved!")


save_cookies(driver)
