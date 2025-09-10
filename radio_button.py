import time
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager

class Radio_button():
    def Radio(self):
        drive= webdriver.Chrome(executable_path="c:\\browserdrivers\\chromedriver.exe")
        drive.get("https://material.angular.io/components/radio/overview")
        r=drive.find_element_by_xpath("//mat-radio-button[@id='mat-radio-2']//div[@class='mat-mdc-radio-touch-target']").is_selected()
        time.sleep(4)
        print(r)
        drive.find_element_by_xpath("//mat-radio-button[@id='mat-radio-2']//div[@class='mat-mdc-radio-touch-target']").click()
        B=drive.find_element_by_xpath("//mat-radio-button[@id='mat-radio-2']//div[@class='mat-mdc-radio-touch-target']").is_selected()
        print(B)
        time.sleep(4)

obj=Radio_button()
obj.Radio()