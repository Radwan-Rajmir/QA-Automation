import time
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager

class Find_element_Css_selector():
    def locket_by_CSS_selector(self):
        drive= webdriver.Chrome(executable_path="c:\\browserdrivers\\chromedriver.exe")
        drive.get("https://secure.yatra.com/social/common/yatra/register")
        drive.find_element_by_css_selector("#login-input").send_keys('test@test.com')
        time.sleep(4)

findbycss= Find_element_Css_selector()
findbycss.locket_by_CSS_selector()