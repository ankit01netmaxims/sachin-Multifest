from tarfile import StreamError
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest

# open the browser
driver = webdriver.Chrome()
driver.fullscreen_window()

# OPEN URL
driver.get("https://app.multifestns.ca/admin/")
driver.maximize_window

wait = WebDriverWait(driver, 10)

email = wait.until(EC.presence_of_element_located((By.NAME, "email")))
email.send_keys("sachin@gmail.com")

password = driver.find_element(By.NAME, "password")
password.send_keys("SunnyDays@2025")

submit = driver.find_element(By.XPATH, "/html/body/div[1]/div/form/div/button").click()

time.sleep(5)

click_event = wait.until(EC.element_to_be_clickable((By.XPATH, "/html[1]/body[1]/main[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/a[1]/div[1]/div[1]/h3[1]")))
click_event.click()

Position = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/main/aside/div[2]/div[1]/div[2]/div/div/div/div/div/div[1]")))
Position.click()

All = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/main/aside/div[2]/div[1]/div[2]/div/div/div/div/div/div[2]/a[1]")))
All.click()

Add_position = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/main/div/div/div/div/div[1]/a/button")))
Add_position.click()

new_position = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/main/div/div/div/form/div[1]/div[1]/div[1]/div/button")))
new_position.click()

title = wait.until(EC.presence_of_element_located((By.NAME, "title")))
title.send_keys("test position 5 ")

description = wait.until(EC.presence_of_element_located((By.XPATH, "/html[1]/body[1]/div[3]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[3]/div[1]/div[1]/div[2]/div[1]")))
description.send_keys("this is test position")

add = wait.until(EC.element_to_be_clickable((By.XPATH, "/html[1]/body[1]/div[3]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[3]/button[1]")))
add.click()

time.sleep(2)

element = wait.until(EC.presence_of_element_located((By.XPATH, "/html/body/main/div/div/div/form/div[1]/div[1]/div[3]")))

driver.execute_script("window.scrollTo(0, 0);")

# Locate the top-most item
top_item = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/main/div/div/div/form/div[1]/div[1]/div[3]/div[1]/div[2]/div/div/div/div[1]/div[1]")))
driver.execute_script("arguments[0].scrollIntoView(true);", top_item)
top_item.click()

select_date_24 = wait.until(EC.element_to_be_clickable((By.XPATH, "/html[1]/body[1]/main[1]/div[1]/div[1]/div[1]/form[1]/div[1]/div[2]/div[2]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[1]/label[1]/span[1]")))
select_date_24.click()

Start_time_1 = driver.find_element(By.NAME, "positions[0].volunteer_shifts[0].shifts[0].start_time")
Start_time_1.send_keys(Keys.COMMAND, "a")
Start_time_1.send_keys(Keys.DELETE)
Start_time_1.send_keys("06:00")

end_time_1 = driver.find_element(By.NAME, "positions[0].volunteer_shifts[0].shifts[0].end_time")
end_time_1.send_keys(Keys.COMMAND, "a")
end_time_1.send_keys(Keys.DELETE)
end_time_1.send_keys("07:00")

Start_time_2 = driver.find_element(By.NAME, "positions[0].volunteer_shifts[0].shifts[1].start_time")
Start_time_2.send_keys(Keys.COMMAND, "a")
Start_time_2.send_keys(Keys.DELETE)
Start_time_2.send_keys("08:00")

end_time_2 = driver.find_element(By.NAME, "positions[0].volunteer_shifts[0].shifts[1].end_time")
end_time_2.send_keys(Keys.COMMAND, "a")
end_time_2.send_keys(Keys.DELETE)
end_time_2.send_keys("09:00")

required = driver.find_element(By.NAME, "positions[0].volunteer_shifts[0].shifts[1].required_volunteers")
required.send_keys(Keys.COMMAND, "a")
required.send_keys(Keys.DELETE)
required.send_keys("2")

Start_time_3 = driver.find_element(By.NAME, "positions[0].volunteer_shifts[0].shifts[2].start_time")
Start_time_3.send_keys(Keys.COMMAND, "a")
Start_time_3.send_keys(Keys.DELETE)
Start_time_3.send_keys("10:00")

end_time_3 = driver.find_element(By.NAME, "positions[0].volunteer_shifts[0].shifts[2].end_time")
end_time_3.send_keys(Keys.COMMAND, "a")
end_time_3.send_keys(Keys.DELETE)
end_time_3.send_keys("11:00")

required = driver.find_element(By.NAME, "positions[0].volunteer_shifts[0].shifts[2].required_volunteers")
required.send_keys(Keys.COMMAND, "a")
required.send_keys(Keys.DELETE)
required.send_keys("3")

select_date_25 = wait.until(EC.element_to_be_clickable((By.XPATH, "/html[1]/body[1]/main[1]/div[1]/div[1]/div[1]/form[1]/div[1]/div[2]/div[2]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[2]/div[1]/div[1]/label[1]/span[1]")))
select_date_25.click()

Start_time_4 = driver.find_element(By.NAME, "positions[0].volunteer_shifts[1].shifts[0].start_time")
Start_time_4.send_keys(Keys.COMMAND, "a")
Start_time_4.send_keys(Keys.DELETE)
Start_time_4.send_keys("12:00")

end_time_4 = driver.find_element(By.NAME, "positions[0].volunteer_shifts[1].shifts[0].end_time")
end_time_4.send_keys(Keys.COMMAND, "a")
end_time_4.send_keys(Keys.DELETE)
end_time_4.send_keys("13:00")

required = driver.find_element(By.NAME, "positions[0].volunteer_shifts[1].shifts[0].required_volunteers")
required.send_keys(Keys.COMMAND, "a")
required.send_keys(Keys.DELETE)
required.send_keys("2")

Start_time_5 = driver.find_element(By.NAME, "positions[0].volunteer_shifts[1].shifts[1].start_time")
Start_time_5.send_keys(Keys.COMMAND, "a")
Start_time_5.send_keys(Keys.DELETE)
Start_time_5.send_keys("14:00")

end_time_5 = driver.find_element(By.NAME, "positions[0].volunteer_shifts[1].shifts[1].end_time")
end_time_5.send_keys(Keys.COMMAND, "a")
end_time_5.send_keys(Keys.DELETE)
end_time_5.send_keys("15:00")

required = driver.find_element(By.NAME, "positions[0].volunteer_shifts[1].shifts[1].required_volunteers")
required.send_keys(Keys.COMMAND, "a")
required.send_keys(Keys.DELETE)
required.send_keys("4")

Start_time_6 = driver.find_element(By.NAME, "positions[0].volunteer_shifts[1].shifts[2].start_time")
Start_time_6.send_keys(Keys.COMMAND, "a")
Start_time_6.send_keys(Keys.DELETE)
Start_time_6.send_keys("16:00")

time.sleep(2)

end_time_6 = driver.find_element(By.NAME, "positions[0].volunteer_shifts[1].shifts[2].end_time")
end_time_6.send_keys(Keys.COMMAND, "a")
end_time_6.send_keys(Keys.DELETE)
end_time_6.send_keys("17:00")

required = driver.find_element(By.NAME, "positions[0].volunteer_shifts[1].shifts[1].required_volunteers")
required.send_keys(Keys.COMMAND, "a")
required.send_keys(Keys.DELETE)
required.send_keys("3")

time.sleep(10)

save_position = wait.until(EC.element_to_be_clickable((By.XPATH, "/html[1]/body[1]/main[1]/div[1]/div[1]/div[1]/form[1]/div[2]/div[1]/div[1]/button[2]"))).click()

time.sleep(5)

driver.quit()
