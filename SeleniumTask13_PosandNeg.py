import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.service import Service
import time
@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()
def test_drag_and_drop_success(driver):
    driver.get("https://jqueryui.com/droppable/")
    driver.switch_to.frame(driver.find_element(By.CSS_SELECTOR, ".demo-frame"))
    source = driver.find_element(By.ID, "draggable")
    target = driver.find_element(By.ID, "droppable")
    ActionChains(driver).drag_and_drop(source, target).perform()
    time.sleep(1)
def test_drag_and_drop_fail(driver):
    driver.get("https://jqueryui.com/droppable/")
    driver.switch_to.frame(driver.find_element(By.CSS_SELECTOR, ".demo-frame"))
    source = driver.find_element(By.ID, "draggable")
    wrong_target = driver.find_element(By.TAG_NAME, "a")
    ActionChains(driver).drag_and_drop(source, wrong_target).perform()
    time.sleep(1)