import time
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager

class CheckBox():
    def Cbox(self):
        drive= webdriver.Chrome(executable_path="c:\\browserdrivers\\chromedriver.exe")
        drive.get("https://www.sugarcrm.com/au/request-demo")
        drive.find_element_by_id("doi0").click()
        time.sleep(4)
        c=drive.find_element_by_id ("doi0").is_selected()
        print(c)
        time.sleep(4)

obj=CheckBox()
obj.Cbox()
