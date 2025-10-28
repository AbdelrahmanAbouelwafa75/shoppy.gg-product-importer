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

#Since you are checking the code I know i could've used functions to make this faster, this is not a production code it is something to make life easier ;).

#ready to use headless function(Brave only, working for macos only)
def prepare_driver():
    BRAVE_PATH = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
    opts = Options()
    opts.binary_location = BRAVE_PATH
    opts.add_experimental_option("excludeSwitches", ["enable-automation"])
    opts.add_argument("--headless")
    #try to change window size to 1920*1080
    opts.add_argument("window-size=1920,1080")
    driver = webdriver.Chrome(options=opts)
    return driver

def wait_for_ready_element(driver, locator, timeout):
    return WebDriverWait(driver, timeout).until(
        EC.visibility_of_element_located(locator)
    )

#can be used and works properly but if there is a captcha you would need to solve it yourself
# def login_to_your_shop(driver):
#     dotenv.load_dotenv()
#     username=os.getenv("username")
#     password=os.getenv("password")
#     wait_for_ready_element(driver,(By.XPATH,'//*[@id="__layout"]/div/div/div[2]/div/validation-observer/div[1]/input'))
#     wait_for_ready_element(driver,(By.XPATH,'//*[@id="__layout"]/div/div/div[2]/div/validation-observer/div[2]/input'))
#     print("Login page loaded....")
#     usernamefield=driver.find_element(By.XPATH,'//*[@id="__layout"]/div/div/div[2]/div/validation-observer/div[1]/input')
#     passwordfield=driver.find_element(By.XPATH,'//*[@id="__layout"]/div/div/div[2]/div/validation-observer/div[2]/input')
#     loginbutton=driver.find_element(By.XPATH,'//*[@id="__layout"]/div/div/div[2]/div/validation-observer/div[5]/span/button')
#     usernamefield.click()
#     usernamefield.send_keys(username)
#     passwordfield.click()
#     passwordfield.send_keys(password)
#     loginbutton.click()

def load_cookies(driver, base_url, path="cookies.json"):
    if os.path.exists(path):
        driver.get(base_url)
        with open(path) as f:
            for c in json.load(f):
                c.pop("expiry", None)
                driver.add_cookie(c)
        driver.refresh()
    return driver


def get_products_from_excel():
    ct = 1
    with open("products.csv","r", encoding="utf-8") as productslist:
        reader=csv.reader(productslist)
        next(reader, None)
        for row in reader:
            name=row[0]
            desc=row[1]
            category=row[3]
            tags=row[4]
            image=row[5]
            ptype=row[6]
            price=row[7]
            send_products_to_shoppy(name,desc,price)
            print(f"Number of products added = {ct}")
            ct += 1

#name,desc,category,tags,image,ptype,price
def send_products_to_shoppy(name,desc,price):
    driver = prepare_driver()
    driver = load_cookies(driver,"https://shoppy.gg/","cookies.json")
    driver.get("https://shoppy.gg/home")
    #add a checker in case the window was small to open hamburger menu ⚠⚠⚠⚠
    #search for dashboard element in sidebar to ensure page is loaded
    wait_for_ready_element(driver,(By.XPATH,'/html/body/div/div[1]/div/div[2]/div[1]/span/div/div/div[1]/div'),10**9)
    print("Login Success, adding products now!")
    print("Please wait, you will be notified once we are done.")
    #ensure products button in sidebar is loaded
    wait_for_ready_element(driver,(By.XPATH,'//*[@id="sidebar"]/ul/li[2]/a'),10**9)
    products_button = driver.find_element(By.XPATH,'//*[@id="sidebar"]/ul/li[2]/a')
    products_button.click()
    #ensure create a product button in sidebar is loaded
    wait_for_ready_element(driver,(By.XPATH,'//*[@id="nav--4349742445"]/li[2]/a'),10**9)
    create_product_button = driver.find_element(By.XPATH,'//*[@id="nav--4349742445"]/li[2]/a')
    create_product_button.click()
    #ensure create a product page is loaded
    wait_for_ready_element(driver,(By.XPATH,'/html/body/div/div[1]/div/div[2]/div[1]/span/div/div/div[2]/div/div[1]/div[1]/div[2]/div[1]/div[1]/div/div/input'),10**9)
    #add name
    cp_title = driver.find_element(By.XPATH,'/html/body/div/div[1]/div/div[2]/div[1]/span/div/div/div[2]/div/div[1]/div[1]/div[2]/div[1]/div[1]/div/div/input')
    cp_title.send_keys(name)
    #add description
    print("Waiting for description box.......")
    wait_for_ready_element(driver,(By.XPATH,'/html/body/div/div[1]/div/div[2]/div[1]/span/div/div/div[2]/div/div[1]/div[1]/div[2]/div[2]/div[2]'),10**9)
    print("description box found!")
    cp_desc_box = driver.find_element(By.XPATH,'/html/body/div[1]/div[1]/div/div[2]/div[1]/span/div/div/div[2]/div/div[1]/div[1]/div[2]/div[2]/div[2]')
    script = "arguments[0].CodeMirror.setValue(arguments[1]);"
    driver.execute_script(script, cp_desc_box, desc)
    #add payment
    #time.sleep(1)
    btc_payment = driver.find_element(By.XPATH,'/html/body/div/div[1]/div/div[2]/div[1]/span/div/div/div[2]/div/div[1]/div[1]/div[2]/div[4]/div[1]/label/span[2]')
    eth_payment = driver.find_element(By.XPATH,'/html/body/div/div[1]/div/div[2]/div[1]/span/div/div/div[2]/div/div[1]/div[1]/div[2]/div[4]/div[2]/label/span[2]')
    ltc_payment = driver.find_element(By.XPATH,'/html/body/div[1]/div[1]/div/div[2]/div[1]/span/div/div/div[2]/div/div[1]/div[1]/div[2]/div[4]/div[3]/label/span[2]')
    paypal_payment = driver.find_element(By.XPATH,'/html/body/div[1]/div[1]/div/div[2]/div[1]/span/div/div/div[2]/div/div[1]/div[1]/div[2]/div[4]/div[4]/label/span[2]')
    #stripe_payment = driver.find_element(By.XPATH,'/html/body/div/div[1]/div/div[2]/div[1]/span/div/div/div[2]/div/div[1]/div[1]/div[2]/div[4]/div[5]/label/span[2]')
    btc_payment.click()
    eth_payment.click()
    ltc_payment.click()
    paypal_payment.click()
    #stripe_payment.click()
    wait_for_ready_element(driver,(By.XPATH,'/html/body/div[1]/div[1]/div/div[2]/div[1]/span/div/div/div[2]/div/div[1]/div[1]/div[2]/div[1]/div[2]/div/div/input'),10**9)
    cp_price = driver.find_element(By.XPATH,'/html/body/div[1]/div[1]/div/div[2]/div[1]/span/div/div/div[2]/div/div[1]/div[1]/div[2]/div[1]/div[2]/div/div/input')
    cp_price.click()
    cp_price.send_keys(price)
    cp_price.send_keys(0)
    cp_price.send_keys(0)
    time.sleep(60)
    cp_createproductbutton = driver.find_element(By.XPATH,'/html/body/div/div[1]/div/div[2]/div[1]/span/div/div/div[3]/div/div/div/button')
    cp_createproductbutton.click()
    time.sleep(3)
    #input("Press Enter to continue......")
    driver.quit()










get_products_from_excel()

