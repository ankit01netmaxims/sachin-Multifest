import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Setup Chrome driver (auto-downloads compatible version)
driver = webdriver.Chrome()
# Maximize window (works in Windows)
driver.maximize_window()

# Open URL
driver.get("https://app.multifestns.ca/volunteer/auth/sign-in")

wait = WebDriverWait(driver, 10)

# Login
email = wait.until(EC.presence_of_element_located((By.XPATH, "/html[1]/body[1]/div[1]/div[1]/form[1]/div[1]/div[1]/label[1]/span[2]/input[1]")))
email.send_keys("sachinchauhan.netmaxims+115@gmail.com")

password = wait.until(EC.presence_of_element_located((By.XPATH, "/html[1]/body[1]/div[1]/div[1]/form[1]/div[1]/div[2]/label[1]/span[2]/input[1]")))
password.send_keys("6c1O#5m>")

submit = driver.find_element(By.XPATH, "/html[1]/body[1]/div[1]/div[1]/form[1]/div[1]/button[1]")
submit.click()

click_volunteer_positions = wait.until(EC.element_to_be_clickable((By.XPATH, "/html[1]/body[1]/main[1]/aside[1]/div[2]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/a[2]/div[1]/span[2]")))
click_volunteer_positions.click()

click_position_1 = wait.until(EC.element_to_be_clickable((By.XPATH, "/html[1]/body[1]/main[1]/div[1]/div[1]/div[2]/div[1]/div[3]/div[1]/button[1]")))
click_position_1.click()

select_shift_1 = wait.until(EC.element_to_be_clickable((By.XPATH, "/html[1]/body[1]/div[3]/div[1]/div[1]/aside[1]/div[2]/form[1]/div[2]/div[1]/div[2]/div[1]/div[2]/div[1]/div[2]/label[1]/span[2]/div[1]/div[1]/span[1]")))
select_shift_1.click()

select_shift_2 = wait.until(EC.element_to_be_clickable((By.XPATH, "/html[1]/body[1]/div[3]/div[1]/div[1]/aside[1]/div[2]/form[1]/div[2]/div[1]/div[2]/div[1]/div[2]/div[1]/div[3]/label[1]/span[2]/div[1]/div[1]/span[1]")))
select_shift_2.click()

select_shift_3 = wait.until(EC.element_to_be_clickable((By.XPATH, "/html[1]/body[1]/div[3]/div[1]/div[1]/aside[1]/div[2]/form[1]/div[2]/div[1]/div[2]/div[1]/div[3]/div[1]/div[2]/label[1]/span[2]/div[1]/div[1]/span[1]")))
select_shift_3.click()

confirm_position_1 = wait.until(EC.element_to_be_clickable((By.XPATH, "/html[1]/body[1]/div[3]/div[1]/div[1]/aside[1]/div[2]/form[1]/div[3]/button[1]")))
confirm_position_1.click()

click_position_2 = wait.until(EC.element_to_be_clickable((By.XPATH, "/html[1]/body[1]/main[1]/div[1]/div[1]/div[2]/div[3]/div[3]/div[1]/button[1]")))
click_position_2.click()    

select_shift_1_pos2 = wait.until(EC.element_to_be_clickable((By.XPATH, "/html[1]/body[1]/div[3]/div[1]/div[1]/aside[1]/div[2]/form[1]/div[2]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/label[1]/span[2]/div[1]/div[1]/span[1]")))
select_shift_1_pos2.click() 

select_shift_2_pos2 = wait.until(EC.element_to_be_clickable((By.XPATH, "/html[1]/body[1]/div[3]/div[1]/div[1]/aside[1]/div[2]/form[1]/div[2]/div[1]/div[2]/div[1]/div[3]/div[1]/div[1]/label[1]/span[2]/div[1]/div[1]/span[1]")))
select_shift_2_pos2.click() 

confirm_position_2 = wait.until(EC.element_to_be_clickable((By.XPATH, "/html[1]/body[1]/div[3]/div[1]/div[1]/aside[1]/div[2]/form[1]/div[3]/button[1]")))
confirm_position_2.click()

time.sleep(5)

driver. Quit()