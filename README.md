# Shoppy.gg Product Importer

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Proof%20of%20Concept-orange.svg)
![Contributions](https://img.shields.io/badge/Contributions-Welcome-brightgreen.svg)

This project automates adding products to [shoppy.gg](https://shoppy.gg) using Selenium, allowing you to bypass the official API when needed.  
It serves as a **proof of concept**, and you are encouraged to modify or improve it through pull requests.

---

## Features
- Adds products to your Shoppy.gg account automatically  
- Saves and reuses login cookies to avoid reauthentication  
- Imports multiple products from a CSV file  
- Minimal setup with lightweight dependencies  

---

## Requirements
- Python 3.8 or higher  
- Google Chrome and a matching ChromeDriver  
- Internet connection  

---

## Installation

Clone the repository:
git clone https://github.com/AbdelrahmanAbouelwafa75/shoppy.gg-product-importer.git
cd shoppy.gg-product-importer



Install required dependencies:
pip install selenium python-dotenv



The following libraries come built into Python and do not require installation:
os
csv
json
time



---

## Folder Structure
shoppy.gg-product-importer/
├── login_cookies_saver.py
├── main.py
├── products.csv
├── .env
└── README.md


---

## Setup and Usage

### Step 1: Save Your Login Cookies
Run the cookie saver to log in and store your Shoppy.gg session cookies locally.  
This is required for the importer to function properly.

python login_cookies_saver.py



### Step 2: Prepare the Product CSV
Fill in `products.csv` with the product details you want to import.

Example CSV format:
product_name,price,description,quantity
Example Product,9.99,This is a sample product description,10



### Step 3: Run the Import Script
Once cookies are saved and `products.csv` is ready, execute:
python main.py


The script will read your CSV file and automatically create the products on Shoppy.gg.


---

## Libraries Used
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



---

## Contributions

Contributions are welcome.  
To contribute:
1. Fork this repository  
2. Make your changes  
3. Submit a pull request  

Please discuss any major feature before implementing it via GitHub issues.

---

## License

This project is licensed under the MIT License.  
