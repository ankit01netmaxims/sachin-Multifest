import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from datetime import datetime
from selenium.common.exceptions import NoSuchElementException


driver = webdriver.Chrome()
driver.get("https://multifestns.ca/application/")

Food_vendor = driver.find_element(By.XPATH, "//*[@id='post-16']/div/div/section[2]/div/div[1]/div/section/div/div/div/div[3]/div/div/div[2]/div")
Food_vendor.click()

WebDriverWait(driver, 10).until(
    lambda d: d.execute_script("return document.readyState") == "complete"
)

click_food_vendor = driver.find_element(By.XPATH, "//*[@id='modal-1201']/div/div[1]/div/a[1]")
click_food_vendor.click()

time.sleep(2)
checkbox = driver.find_element(By.XPATH, "//input[@name='tent_requirement']/..")

# Click the checkbox
checkbox.click()

circuit = driver.find_element(By.XPATH, "//*[@id='headlessui-listbox-button-:r6:']")
circuit.click()
select_circuit = driver.find_element(By.XPATH, "//div[@role='option' and contains(@class, 'rizzui-select-option') and .//div[text()='4']]")
select_circuit.click()

Read_more = driver.find_element(By.XPATH, "/html/body/main/div/div[2]/div/div/form/div[2]/div/div/div/div[1]/a")
Read_more.click()
click_read_more = driver.find_element(By.XPATH, "//label[.//input[@name='rules_confirmation']]")
click_read_more.click()

Business_name = driver.find_element(By.NAME, "business_name")
Business_name.send_keys("dfgsdfgdsfg")

time.sleep(3)

Business_Alias = driver.find_element(By.NAME, "business_alis_name")
Business_Alias.send_keys("xcvxcvxcv")

Cultural_Represented = driver.find_element(By.NAME, "culture_represented")
Cultural_Represented.send_keys("Indian")

Profile_image = driver.find_element(By.XPATH, "//label[contains(@class, 'cursor-pointer')]//input[@type='file']")
Profile_image.send_keys("/Users/netmaximstechnologies/Downloads/intelelectric-logo.png")

Booth_Description = driver.find_element(By.NAME, "booth_description")
Booth_Description.send_keys("This is a test booth description")

time.sleep(3)

Street_Address = driver.find_element(By.NAME, "address")
Street_Address.send_keys("123 Main St")

City = driver.find_element(By.NAME, "city")
City.send_keys("New York")

provincen = driver.find_element(By.NAME, "province")
provincen.send_keys("New York")

zip_code = driver.find_element(By.NAME, "postal_code")
zip_code.send_keys("100011")

time.sleep(3)

Contact_Person_on_Event = driver.find_element(By.NAME, "first_name")
Contact_Person_on_Event.send_keys("Sachin")

Contact_Person_on_Event_Phone = driver.find_element(By.NAME, "phone")
Contact_Person_on_Event_Phone.send_keys("8965236666")

Contact_Person_Email = driver.find_element(By.NAME, "email")
Contact_Person_Email.send_keys("test123@example.com")

Confirm_Email = driver.find_element(By.NAME, "confirm_email")
Confirm_Email.send_keys("test123@example.com")

time.sleep(2)

email = Contact_Person_Email.get_attribute('value')
confirm_email = Confirm_Email.get_attribute('value')
assert email == confirm_email, "Email addresses do not match"

website = driver.find_element(By.NAME, "website")
website.send_keys("https://www.example.com")

twitter = driver.find_element(By.NAME, "twitter")
twitter.send_keys("test")

facebook = driver.find_element(By.NAME, "facebook")
facebook.send_keys("test")

time.sleep(4)

instagram = driver.find_element(By.NAME, "instagram")
instagram.send_keys("test")

tiktok = driver.find_element(By.NAME, "tiktok")
tiktok.send_keys("test")

time.sleep(3)

# confirm_address = driver.find_element(By.XPATH, "/html/body/main/div/div[2]/div/div/form/div[3]/div/div/div/div/div/div/div[8]/div[1]/div/label/span[1]/svg").click()

yoyo = driver.find_element(By.XPATH,"//p[@class='text-[#222] text-[15px] font-[500]']").click()

time.sleep(2)

Invoice_Email_Address = driver.find_element(By.NAME, "invoice_email")
Invoice_Email_Address.send_keys("kumarsaanu@gmail.com")

Confirm_Email_Address = driver.find_element(By.NAME, "confirm_email2")
Confirm_Email_Address.send_keys("kumarsaanu@gmail.com")

time.sleep(3)

read_more = driver.find_element(By.XPATH, "/html/body/main/div/div[2]/div/div/form/div[3]/div/div/div/div/div/div/div[10]/div/div/div[1]/a")
read_more.click()

accept = driver.find_element(By.XPATH, "//div[@class='w-full h-full bg-white my-10 rounded-2xl']//*[@class='rizzui-checkbox-icon peer-checked:opacity-100 absolute opacity-0 top-0 left-0 text-primary-foreground h-6 w-6']")
accept.click()

applicant_name = driver.find_element(By.NAME, "applicant_name")
applicant_name.send_keys("sachin111chauhan")

submit = driver.find_element(By.XPATH, "/html/body/main/div/div[2]/div/div/form/div[4]/button")
submit.click()

time.sleep(3)

# Screenshot and report logic

timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
screenshot_path = f"screenshot_{timestamp}.png"
report_path = f"submission_report_{timestamp}.txt"

driver.save_screenshot(screenshot_path)

try:
    success_message = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//p[contains(text(), 'Thank you') or contains(text(), 'successfully')]"))
    )
    with open(report_path, "w") as report:
        report.write("✅ Form submitted successfully.\n")
except Exception:
    error_elements = driver.find_elements(By.XPATH, "//*[contains(@class, 'error') or contains(text(), 'required') or contains(text(), 'invalid')]")
    error_messages = [elem.text for elem in error_elements if elem.text.strip()]
    with open(report_path, "w") as report:
        report.write("❌ Form submission failed.\n")
        report.write("Issues Found:\n")
        report.write("\n".join(error_messages) if error_messages else "No visible error messages detected.")

print(f"Report saved to: {report_path}")
print(f"Screenshot saved to: {screenshot_path}")
