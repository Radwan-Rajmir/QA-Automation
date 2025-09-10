import time
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

class Link_Text():
    def Find_link_text(self):
        drive= webdriver.Chrome(executable_path="c:\\browserdrivers\\chromedriver.exe")
        drive.get("https://secure.yatra.com/social/common/yatra/register")
        #drive.find_element_by_tag_name ('input').send_keys('asd@vv.com')
        drive.find_element(By.CLASS_NAME,'email-login-box').send_keys('asd@vv.com')
        time.sleep(5)

finflinktext= Link_Text()
finflinktext.Find_link_text()