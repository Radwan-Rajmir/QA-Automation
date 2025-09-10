import time
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager

class EnableDesable():
    def is_enable(self):
        drive= webdriver.Chrome(executable_path="c:\\browserdrivers\\chromedriver.exe")
        drive.get("https://training.openspan.com/login")
        state=drive.find_element_by_xpath("//input[@id='login_button']").is_enabled()
        print(state)

        state=drive.find_element_by_xpath("//input[@id='user_name']").send_keys("asrjkfhajk")
        time.sleep(5)
        state=drive.find_element_by_xpath("//input[@id='user_pass']").send_keys("asrjkfhajk")
        time.sleep(5)
        state=drive.find_element_by_xpath("//input[@id='login_button']").is_enabled()
        print(state)
        
        time.sleep(5)
findbyID= EnableDesable()
findbyID.is_enable()