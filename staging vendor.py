import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from datetime import datetime
from selenium.common.exceptions import NoSuchElementException

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://app.multifestns.ca/applications/")

# Select Vendor tab
vendor = driver.find_element(By.XPATH, "/html/body/main/div/div[2]/ul/li[1]/a").click()
time.sleep(5)

# Select Tent Requirement checkbox
checkbox = driver.find_element(By.XPATH, "//input[@type='checkbox' and @name='tent_requirement']")
driver.execute_script("arguments[0].checked = true;", checkbox)
time.sleep(3)

# --- Fill Form Details ---
Business_name = driver.find_element(By.NAME, "business_name")
Business_name.send_keys("Global Taste Delights")

time.sleep(2)
Business_Alias = driver.find_element(By.NAME, "business_alis_name")
Business_Alias.send_keys("GTD Foods")

Cultural_Represented = driver.find_element(By.NAME, "culture_represented")
Cultural_Represented.send_keys("Caribbean")

# Upload logo image
Profile_image = driver.find_element(By.XPATH, "//label[contains(@class, 'cursor-pointer')]//input[@type='file']")
Profile_image.send_keys("/Users/netmaximstechnologies/Downloads/sample-logo.png")

Booth_Description = driver.find_element(By.NAME, "booth_description")
Booth_Description.send_keys("Global Taste Delights offers authentic Caribbean food and beverages. Our booth features signature jerk chicken, tropical smoothies, and handmade sauces.")

time.sleep(3)

# Address Details
Street_Address = driver.find_element(By.NAME, "address")
Street_Address.send_keys("112 Harbour Street")

City = driver.find_element(By.NAME, "city")
City.send_keys("Halifax")

provincen = driver.find_element(By.NAME, "province")
provincen.send_keys("Nova Scotia")

zip_code = driver.find_element(By.NAME, "postal_code")
zip_code.send_keys("B3H 4P7")

time.sleep(2)

# Contact Person Details
Contact_Person_on_Event = driver.find_element(By.NAME, "first_name")
Contact_Person_on_Event.send_keys("Michael Johnson")

Contact_Person_on_Event_Phone = driver.find_element(By.NAME, "phone")
Contact_Person_on_Event_Phone.send_keys("7825558920")

Contact_Person_Email = driver.find_element(By.NAME, "email")
Contact_Person_Email.send_keys("sachinchauhan.netmaxims+772@gmail.com")

Confirm_Email = driver.find_element(By.NAME, "confirm_email")
Confirm_Email.send_keys("sachinchauhan.netmaxims+772@gmail.com")

# Validate emails match
email = Contact_Person_Email.get_attribute('value')
confirm_email = Confirm_Email.get_attribute('value')
assert email == confirm_email, "Email addresses do not match"

# Business Links
website = driver.find_element(By.NAME, "website")
website.send_keys("https://www.gtdfoods.com")

twitter = driver.find_element(By.NAME, "twitter")
twitter.send_keys("https://twitter.com/gtdfoods")

facebook = driver.find_element(By.NAME, "facebook")
facebook.send_keys("https://facebook.com/gtdfoods")

instagram = driver.find_element(By.NAME, "instagram")
instagram.send_keys("https://instagram.com/gtdfoods")

tiktok = driver.find_element(By.NAME, "tiktok")
tiktok.send_keys("https://tiktok.com/@gtdfoods")

time.sleep(3)

# Click on Payment/Invoice section
yoyo = driver.find_element(By.XPATH, "//p[@class='text-[#222] text-[15px] font-[500]']")
yoyo.click()
time.sleep(2)

# Invoice Emails
Invoice_Email_Address = driver.find_element(By.NAME, "invoice_email")
Invoice_Email_Address.send_keys("sachinchauhan.netmaxims+778@gmail.com")

Confirm_Email_Address = driver.find_element(By.NAME, "confirm_email2")
Confirm_Email_Address.send_keys("sachinchauhan.netmaxims+778@gmail.com")

time.sleep(5)

# Read more and accept terms
read_more = driver.find_element(By.XPATH, "/html/body/main/div/div[2]/div/div/form/div[3]/div/div/div/div/div/div/div[10]/div/div/div[1]/a")
read_more.click()

accept = driver.find_element(By.XPATH, "//div[@class='w-full h-full bg-white my-10 rounded-2xl']//*[@class='rizzui-checkbox-icon peer-checked:opacity-100 absolute opacity-0 top-0 left-0 text-primary-foreground h-6 w-6']")
accept.click()

# Applicant name and submit
applicant_name = driver.find_element(By.NAME, "applicant_name")
applicant_name.send_keys("Michael Johnson")

submit = driver.find_element(By.XPATH, "/html/body/main/div/div[2]/div/div/form/div[4]/button")
submit.click()

time.sleep(3)

# --- Reporting and Screenshot ---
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
        if error_messages:
            report.write("\n".join(error_messages))
        else:
            report.write("No visible error messages detected.")

print(f"Report saved to: {report_path}")
print(f"Screenshot saved to: {screenshot_path}")

driver.quit()
