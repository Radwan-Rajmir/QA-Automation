from selenium import webdriver

driver = webdriver.Edge(executable_path="c:\\browserdrivers\\msedgedriver.exe")
driver.get("https://merchant.odelltech.com/")



input("Press Enter to close the browser...")
driver.quit() 