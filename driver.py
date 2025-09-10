
import time
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager

class Driver():
    def demo_driver(self):
        driver= webdriver.Chrome(executable_path="c:\\browserdrivers\\chromedriver.exe")
        driver.get("https://training.rcvacademy.com")
        print(driver.current_url)
        print(driver.title)
        driver.maximize_window()
        driver.fullscreen_window()
        driver.refresh()
        driver.find_element_by_link_text('ALL COURSES').click()
        time.sleep(4)
        driver.back()
        time.sleep(4)
        driver.forward()
        time.sleep(4)
        driver.minimize_window()

        time.sleep(4)
        driver.quit()

ddriver= Driver()
ddriver.demo_driver()