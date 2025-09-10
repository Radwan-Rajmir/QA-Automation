import time
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager

class Find_element_expath():
    def locket_by_expath(self):
        drive= webdriver.Chrome(executable_path="c:\\browserdrivers\\chromedriver.exe")
        drive.get("https://secure.yatra.com/social/common/yatra/register")
        drive.find_element_by_xpath("//input[@id='login-input']").send_keys('test@test.com')
        time.sleep(5)

findbyxpath=Find_element_expath()
findbyxpath.locket_by_expath()