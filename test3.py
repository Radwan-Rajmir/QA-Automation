from selenium import webdriver

drive=webdriver.Edge(executable_path="c:\\browserdrivers\\msedgedriver.exe")
drive.get("https://merchant.odelltech.com/")

input("press enter to cloce the browser")
drive.quit()