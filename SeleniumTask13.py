from actions_template import make_driver,wait_visible
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from time import sleep
d= make_driver()
d.get("https://jqueryui.com/droppable/")
iframe=wait_visible(d,"//iframe[@class='demo-frame']")
d.switch_to.frame(iframe)
src = wait_visible(d,"//div[@id='draggable']")
dst= wait_visible(d,"//div[@id='droppable']")
ActionChains(d).drag_and_drop(src,dst).perform()
print("DroppableText :" , dst.text)
sleep(5)