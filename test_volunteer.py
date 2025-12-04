from tarfile import StreamError
# from pytest_selenium import driver
from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
import pytest
from selenium.webdriver.support.ui import Select

# open the browser
driver = webdriver.Chrome()

# OPEN URL
driver.get("https://multifestns.ca/application/")

time.sleep(8)

# select the volunteer application
volunteer_app = driver.find_element(By.XPATH, "/html/body/main/div/div[2]/ul/li[4]/a")
volunteer_app.click()

time.sleep(8)

# refresh the page
driver.refresh()


# wait for the page to load completely
WebDriverWait(driver, 10).until(
    lambda d: d.execute_script("return document.readyState") == "complete"
)

First_Name = driver.find_element(By.NAME, "first_name")
First_Name.send_keys("samay 5")

Second_Name = driver.find_element(By.NAME, "last_name")
Second_Name.send_keys("Chauhan")

Phone_Number = driver.find_element(By.NAME, "phone")
Phone_Number.send_keys(9476572003)

Email = driver.find_element(By.NAME, "email")
Email.send_keys("sachinchauhan.netmaxims+305@gmail.com")

Street_Address = driver.find_element(By.NAME, "street_address")
Street_Address.send_keys("new okla residence")

City = driver.find_element(By.NAME, "city")
City.send_keys("NewYork")

Province = driver.find_element(By.NAME, "province")
Province.send_keys("Town")

Postal_Code = driver.find_element(By.NAME, "postal_code")
Postal_Code.send_keys(876567)

emergency_name = driver.find_element(By.NAME, "emergency_name").send_keys("beta")

emergency_contact = driver.find_element(By.NAME, "emergency_contact").send_keys(3396101236)

Photo = driver.find_element(By.XPATH, "//input[@type='file' and contains(@class, 'hidden') and @accept='image/*']")
Photo.send_keys("/Users/netmaximstechnologies/Downloads/intelelectric-logo.png")

Age = driver.find_element(By.XPATH,"//span[contains(@class, 'rizzui-select-value') and normalize-space(text())='Select']")
Age.click()
select_age = driver.find_element(By.XPATH,
                                 "//div[contains(@class, 'text-foreground') and normalize-space(text())='Yes']")
select_age.click()

Country = driver.find_element(By.XPATH,"//span[contains(@class, 'rizzui-select-value') and normalize-space(text())='Select...']")
Country.click()
select_country = driver.find_element(By.XPATH,"//div[contains(@class, 'text-foreground') and normalize-space(text())='Cabo Verde']").click()

culture = driver.find_element(By.NAME, "cultural_background")
culture.send_keys("Indian")

minority = driver.find_element(By.XPATH,"//span[contains(@class, 'rizzui-select-value') and normalize-space(text())='Select']").click()
select_minority = driver.find_element(By.XPATH, "//div[@role='option' and .//div[text()='No']]").click()

Indigineous = driver.find_element(By.XPATH,"//span[@class='rizzui-select-value block w-full truncate text-left rtl:text-right text-muted-foreground pe-2.5' and text()='Select']").click()
Indigineous_select = driver.find_element(By.XPATH,"//div[contains(@class, 'rizzui-select-option') and @role='option' and .//div[text()='No']]").click()

Gender = driver.find_element(By.XPATH, "//span[contains(@class, 'rizzui-select-value') and text()='Select']").click()
select_gender = driver.find_element(By.XPATH,"//div[contains(@class, 'rizzui-select-option') and @role='option' and .//div[text()='Male']]").click()

language = driver.find_element(By.NAME, "language")
language.send_keys("Hindi, French and English")

experience = driver.find_element(By.NAME, "experience")
experience.send_keys("1 year")

Social_media = driver.find_element(By.XPATH,"/html/body/main/div/div[2]/div/div/form/div[3]/div[1]/div[1]/div/div[2]/label/input").click()

twitter = driver.find_element(By.NAME, "twitter")
twitter.send_keys("sachinchauhan")

Facebook = driver.find_element(By.NAME, "facebook")
Facebook.send_keys("sachinchauhan")

Instagram = driver.find_element(By.NAME, "instagram")
Instagram.send_keys("sachinchauhan")

Tiktok = driver.find_element(By.NAME, "tiktok")
Tiktok.send_keys("sachinchauhan")


select_facebook = driver.find_element(By.XPATH, "//span[normalize-space()='Facebook']").click()
select_instagram = driver.find_element(By.XPATH, "//span[contains(text(),'Instagram')]").click()

Size = driver.find_element(By.XPATH,"/html/body/main/div/div[2]/div/div/form/div[3]/div[3]/div/div/div[4]/label/input").click()

time.sleep(2)
read_more = driver.find_element(By.XPATH, "/html/body/main/div/div[2]/div/div/form/div[3]/div[4]/div/div/div/a").click()

click_read_more = driver.find_element(By.XPATH,"/html/body/main/div/div[2]/div/div/form/div[3]/div[5]/div[1]/label").click()

appear_name = driver.find_element(By.NAME, "applicant_name")
appear_name.send_keys("sachin1024chauhan")

Submit = driver.find_element(By.XPATH, "/html/body/main/div/div[2]/div/div/form/div[4]/button").click()

time.sleep(8)

