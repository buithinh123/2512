from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest
from time import sleep
from pages.login_page import LoginPage
from utils.config_reader import ConfigReader
class TestLogin:
    def test_login_pass(self, driver):
        #ConfigReader.load_config()
        #ConfigReader.get_base_url()
        #ConfigReader.get_username()
        #ConfigReader.get_password()
        
        login_page = LoginPage(driver) 
        driver.get(ConfigReader.get_base_url())
        sleep(5)
        login_page.login_page(ConfigReader.get_username(), ConfigReader.get_password())
        #login_page = LoginPage(driver)  
        #login_page.login_page("Admin", "admin123")       
    
        # driver = webdriver.Chrome()
        # base_url = "https://opensource-demo.orangehrmlive.com/"
        # driver.get(base_url)
        # # phong to 
        # driver.maximize_window()
        # # cho SUT to be fully load
        # sleep(5)
        # # enetr user and password
        # driver.find_element(By.NAME, "username").send_keys("Admin")
        # driver.find_element(By.NAME,"password").send_keys("admin123")
        # #click button login
        # driver.find_element(By.CSS_SELECTOR,".oxd-button").click()
        # #driver.find_element(By.XPATH,"//button[@type='submit']").click()
        sleep(5)
        assert driver.find_element(By.CSS_SELECTOR,".oxd-text--h6").text =="Dashboard"
        
