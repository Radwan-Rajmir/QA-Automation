
import time
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager

class GetAttribute():
    def get_attribute(self):
        drive= webdriver.Chrome(executable_path="c:\\browserdrivers\\chromedriver.exe")
        drive.get("https://www.yatra.com")
        attribute=drive.find_element_by_xpath("//div[@class='ripple-parent search-height demo-icon icon-go']//input[@id='BE_flight_flsearch_btn']").get_attribute("class")
        
        print(attribute) 
        time.sleep(5)
attrobj= GetAttribute()
attrobj.get_attribute()