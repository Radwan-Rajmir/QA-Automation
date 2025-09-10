from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager

drive = webdriver.Chrome(ChromeDriverManager().install())

drive.get("https://merchant.odelltech.com/")

drive.quit()
