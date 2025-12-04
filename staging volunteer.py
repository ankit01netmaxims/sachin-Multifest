from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

# Launch Chrome browser
driver = webdriver.Chrome()
driver.get("https://app.multifestns.ca/application/")

# Click Volunteer Application
volunteer_app = driver.find_element(By.XPATH, "/html/body/main/div/div[2]/ul/li[4]/a")
volunteer_app.click()
driver.refresh()

WebDriverWait(driver, 10).until(
    lambda d: d.execute_script("return document.readyState") == "complete"
)

# Volunteer Information
driver.find_element(By.NAME, "first_name").send_keys("Oliver")
driver.find_element(By.NAME, "last_name").send_keys("Hughes")
driver.find_element(By.NAME, "phone").send_keys("+447892331564")
driver.find_element(By.NAME, "email").send_keys("oliver.hughes.volunteer@outlook.com")
driver.find_element(By.NAME, "street_address").send_keys("21 Greenfield Road")
driver.find_element(By.NAME, "city").send_keys("Birmingham")
driver.find_element(By.NAME, "province").send_keys("West Midlands")
driver.find_element(By.NAME, "postal_code").send_keys("B15 2TT")

# Emergency Contact
driver.find_element(By.NAME, "emergency_name").send_keys("Amelia Hughes")
driver.find_element(By.NAME, "emergency_contact").send_keys("+447732540981")

# Upload Photo
photo = driver.find_element(
    By.XPATH, "//input[@type='file' and contains(@class, 'hidden') and @accept='image/*']"
)
photo.send_keys("/Users/netmaximstechnologies/Downloads/intelelectric-logo.png")

# Age Confirmation
driver.find_element(By.XPATH, "//span[contains(text(),'Select')]").click()
driver.find_element(By.XPATH, "//div[contains(text(),'Yes')]").click()

# Country Selection
driver.find_element(By.XPATH, "//span[contains(text(),'Select...')]").click()
driver.find_element(By.XPATH, "//div[contains(text(),'United Kingdom')]").click()

# Cultural Background
driver.find_element(By.NAME, "cultural_background").send_keys("British")

# Minority
driver.find_element(By.XPATH, "//span[contains(text(),'Select')]").click()
driver.find_element(By.XPATH, "//div[@role='option']//div[text()='No']").click()

# Indigenous
driver.find_element(By.XPATH, "//span[text()='Select']").click()
driver.find_element(By.XPATH, "//div[@role='option']//div[text()='No']").click()

# Gender
driver.find_element(By.XPATH, "//span[text()='Select']").click()
driver.find_element(By.XPATH, "//div[@role='option']//div[text()='Male']").click()

# Language & Experience
driver.find_element(By.NAME, "language").send_keys("English, Spanish")
driver.find_element(By.NAME, "experience").send_keys(
    "3 years of volunteering with community outreach and international cultural programs."
)

# Social Media Checkboxes
driver.find_element(
    By.XPATH, "/html/body/main/div/div[2]/div/div/form/div[3]/div[1]/div[1]/div/div[2]/label/input"
).click()

# Social Media Links
driver.find_element(By.NAME, "twitter").send_keys("twitter.com/oliver_hughes_uk")
driver.find_element(By.NAME, "facebook").send_keys("facebook.com/oliver.hughes")
driver.find_element(By.NAME, "instagram").send_keys("instagram.com/oliver.hughes.volunteer")
driver.find_element(By.NAME, "tiktok").send_keys("tiktok.com/@oliverhughes")

# Select social media platforms
driver.find_element(By.XPATH, "//span[normalize-space()='Facebook']").click()
driver.find_element(By.XPATH, "//span[contains(text(),'Instagram')]").click()

# T-shirt size
driver.find_element(
    By.XPATH, "/html/body/main/div/div[2]/div/div/form/div[3]/div[3]/div/div/div[4]/label/input"
).click()

time.sleep(2)

# Read More section
driver.find_element(By.XPATH, "/html/body/main/div/div[2]/div/div/form/div[3]/div[4]/div/div/div/a").click()
driver.find_element(By.XPATH, "/html/body/main/div/div[2]/div/div/form/div[3]/div[5]/div[1]/label").click()

# Appear name
driver.find_element(By.NAME, "applicant_name").send_keys("Volunteer Oliver Hughes")

# Submit
driver.find_element(By.XPATH, "/html/body/main/div/div[2]/div/div/form/div[4]/button").click()

time.sleep(8)
driver.quit()
