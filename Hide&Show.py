import time
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager


class Hide_Show():
    def hide_show(self):
        drive= webdriver.Chrome(executable_path="c:\\browserdrivers\\chromedriver.exe")
        drive.get("https://www.w3schools.com/howto/howto_js_toggle_hide_show.asp")
        hi=drive.find_element_by_xpath("//div[@id='myDIV']").is_displayed()
        print(hi)
        time.sleep(4)
        drive.find_element_by_xpath("//button[@class='ws-btn w3-hover-black w3-dark-grey']").click()
        hii=drive.find_element_by_xpath("//div[@id='myDIV']").is_displayed()
        print(hii)
      
        time.sleep(5)

    def hide_show_yatra(self):
        drive= webdriver.Chrome(executable_path="c:\\browserdrivers\\chromedriver.exe")
        drive.get("https://www.yatra.com/hotels")
        drive.find_element_by_xpath("//label[normalize-space()='Traveller and Hotel']").click()
        time.sleep(4)
        drive.find_element_by_xpath("//div[@class='hotel_passengerBox dflex relative']//div[3]//div[1]//div[1]//span[2]").click()
        ya=drive.find_element_by_xpath("//select[@class='ageselect']").is_displayed()
        print(ya)
        
        time.sleep(4)
        drive.find_element_by_xpath("//div[@class='hotel_passengerBox dflex relative']//div[3]//div[1]//div[1]//span[1]").click()
        ya1=drive.find_element_by_xpath("//select[@class='ageselect']").is_displayed()
        time.sleep(4)
        

        print(ya1)
        

hideshow = Hide_Show()
#hideshow.hide_show()
hideshow.hide_show_yatra()