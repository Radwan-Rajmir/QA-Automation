from selenium import webdriver

drive=webdriver.Chrome(executable_path="c:\\browserdrivers\\chromedriver.exe")
drive.get("https://merchant.odelltech.com/")
input("Press Enter to close the browser...")
driver.quit()