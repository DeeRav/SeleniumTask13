from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
def make_driver():
    d= webdriver.Firefox()
    d.maximize_window()
    d.implicitly_wait(5)
    return d
def wait_visible(driver,xpath,timeout=10):

    return WebDriverWait(driver,timeout).until(
        EC.visibility_of_element_located((By.XPATH,xpath))
    )

