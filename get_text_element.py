
import time
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager

class GetTextElement():
    def text_element(self):
        drive= webdriver.Chrome(executable_path="c:\\browserdrivers\\chromedriver.exe")
        drive.get("https://www.yatra.com")
        text=drive.find_element_by_xpath("//li[@href='https://www.yatra.com/seo-source/top-routes-services-with-lowest-fare-date?fromCityCode='][normalize-space()='BANGALORE']").text
        #text1= drive.find_element_by_partial_link_text ('Yatra for Busi').text
        print(text) 
        time.sleep(5)

finflinktext= GetTextElement()
finflinktext.text_element()