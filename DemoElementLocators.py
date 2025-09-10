import time
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager

class DemoFindElementbyIDAndName():
    def locket_by_id__demo(self):
        drive = webdriver.Chrome(executable_path="c:\\browserdrivers\\chromedriver.exe")
        drive.get("https://secure.yatra.com/social/common/yatra/register")
        drive.find_element_by_name('login-input').send_keys('test@test.com')
        time.sleep(4)
findbyid= DemoFindElementbyIDAndName()

findbyid.locket_by_id__demo()