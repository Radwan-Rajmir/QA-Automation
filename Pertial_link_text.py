import time
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager

class Link_Text():
    def Find_link_text(self):
        drive= webdriver.Chrome(executable_path="c:\\browserdrivers\\chromedriver.exe")
        drive.get("https://www.yatra.com/")
        drive.find_element_by_partial_link_text ('Yatra for Busi').click()
        time.sleep(5)

finflinktext= Link_Text()
finflinktext.Find_link_text()