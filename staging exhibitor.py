from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://app.multifestns.ca/applications/")
time.sleep(3)

wait = WebDriverWait(driver, 10)

# Click required tabs and checkboxes
wait.until(EC.presence_of_element_located((By.XPATH, "/html/body/main/div/div[2]/ul/li[2]/a"))).click()
time.sleep(3)

wait.until(EC.presence_of_element_located((By.XPATH, "/html/body/main/div/div[2]/div/div/form/div[1]/div/div[2]/div/div/div/div/div[1]/div/div[2]/div[1]/label"))).click()
time.sleep(3)

# Select options and check other boxes
wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div:nth-child(3) label svg"))).click()
time.sleep(3)

driver.find_element(By.XPATH, "//input[contains(@value,'2')]").click()
time.sleep(10)

# Fill out the form
driver.find_element(By.NAME, "business_name").send_keys("NovaEdge Analytics Corp.")
driver.find_element(By.NAME, "business_alis_name").send_keys("NovaEdge")
driver.find_element(By.NAME, "culture_represented").send_keys("French")
time.sleep(10)

# File uploads (uncomment and update file path if needed)
# driver.find_element(By.XPATH, "//input[@type='file']").send_keys("/path/to/your/file.png")

driver.find_element(By.NAME, "booth_description").send_keys("The Global Innovators Summit 2025 celebrates the spirit of entrepreneurship and technology. Participants from around the world gather to share startup ideas, attend panel discussions, and explore collaboration opportunities across industries like fintech, mobility, and sustainability.")
time.sleep(3)

driver.find_element(By.NAME, "address").send_keys("Harbourview Convention Centre")
driver.find_element(By.NAME, "city").send_keys("Sydney")
driver.find_element(By.NAME, "province").send_keys("Australia")
driver.find_element(By.NAME, "postal_code").send_keys("100011")
time.sleep(10)

driver.find_element(By.XPATH, "//label[@class='rizzui-checkbox-container flex cursor-pointer flex-row items-center']//*[@class='rizzui-checkbox-icon peer-checked:opacity-100 absolute opacity-0 top-0 left-0 text-primary-foreground h-6 w-6']").click()

driver.find_element(By.NAME, "invoice_email").send_keys("sachinchauhan.netmaxims+99@gmail.com")
driver.find_element(By.NAME, "confirm_email").send_keys("sachinchauhan.netmaxims+99@gmail.com")

driver.find_element(By.NAME, "first_name").send_keys("John Doe")
driver.find_element(By.NAME, "email").send_keys("sachinchauhan.netmaxims+77@gmail.com")
driver.find_element(By.NAME, "confirm_email2").send_keys("sachinchauhan.netmaxims+77@gmail.com")

driver.find_element(By.NAME, "phone").send_keys("3234167890")
driver.find_element(By.NAME, "website").send_keys("sachinchauhan.netmaxims+602@gmail.com")

time.sleep(10)

# Submit form
driver.find_element(By.XPATH, "//button[@type='submit']").click()
time.sleep(5)

driver.quit()
