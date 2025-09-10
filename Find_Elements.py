import time
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

class Find_elements():
    def find_elemnts(self):
        drive= webdriver.Chrome(executable_path="c:\\browserdrivers\\chromedriver.exe")
        drive.get("https://www.yatra.com/")
        #lists= drive.find_elements_by_tag_name('a')
        lists= drive.find_elements(By.TAG_NAME, 'a')

        for i in lists:
            print(i.text)
        #print(len(lists))
        time.sleep(4)

find_element= Find_elements()
find_element.find_elemnts()
