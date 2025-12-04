import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC, wait
import time


# Define fixture for browser setup
@pytest.fixture(params=["chrome", "firefox", "edge"])
def driver(request):
    browser = request.param
    if browser == "chrome":
        driver = webdriver.Chrome()
    else:
        raise ValueError(f"Browser {browser} is not supported.")

    driver.maximize_window()
    yield driver
    driver.quit()


# Test case using the fixture
def test_multifest_application(driver):
    driver.get("https://multifestns.ca/application/")

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH,
                                        "//*[@id='post-16']/div/div/section[2]/div/div[1]/div/section/div/div/div/div[3]/div/div/div[2]/div"))
    ).click()
    #
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//*[@id='modal-1201']/div/div[1]/div/a[2]"))).click()

    driver.find_element(By.XPATH, "//div[@class='rizzui-checkbox-root flex flex-col table_requirement']//*[@class='rizzui-checkbox-icon peer-checked:opacity-100 absolute opacity-0 left-0 text-primary-foreground h-5 w-5 top-0.5 pb-1']").click()
    time.sleep(3)
    driver.find_element(By.XPATH, "//a[@class='text-[#C41C72] flex gap-2 w-max items-center border-b border-[#C41C72] pb-[2px] text-[16px]']").click()
    driver.find_element(By.XPATH, "//div[contains(@class,'rizzui-checkbox-root flex flex-col rules_confirmation')]//span[contains(@class,'relative leading-none')]//*[name()='svg']").click()



    # Fill out the form
    driver.find_element(By.NAME, "business_name").send_keys("BluePeak Innovations Inc.")
    driver.find_element(By.NAME, "business_alis_name").send_keys("BluePeak Labs")
    driver.find_element(By.NAME, "culture_represented").send_keys("French")
    time.sleep(3)

    # File uploads
    # driver.find_element(By.XPATH, "//input[@type='file']").send_keys("/path/to/your/file.png")
    driver.find_element(By.NAME, "booth_description").send_keys("Visit Nexora Technologies’ booth to explore our latest AI-driven automation testing tools and frameworks. Get live demos, interact with our QA experts, and discover how automation can accelerate your testing lifecycle and improve product quality. Exclusive trial access and swags are available for visitors.")
    time.sleep(3)

    driver.find_element(By.NAME, "address").send_keys("Cape Gateway Centre")
    driver.find_element(By.NAME, "city").send_keys("Cape Town")
    driver.find_element(By.NAME, "province").send_keys("V&A Waterfront")
    driver.find_element(By.NAME, "postal_code").send_keys("80001")
    time.sleep(3)
    driver.find_element(By.XPATH,"//div[@class='rizzui-checkbox-root flex flex-col same_address_invoice']//span[@class='relative leading-none']//*[name()='svg']").click()
    driver.find_element(By.NAME, "invoice_email").send_keys("sachinchauhan.netmaxims+356@gmail.com")
    driver.find_element(By.NAME, "confirm_email").send_keys("sachinchauhan.netmaxims+356@gmail.com")

    driver.find_element(By.NAME, "first_name").send_keys("John Shaw")
    driver.find_element(By.NAME, "email").send_keys("sachinchauhan.netmaxims+806@gmail.com")
    driver.find_element(By.NAME, "confirm_email2").send_keys("sachinchauhan.netmaxims+806@gmail.com")

    driver.find_element(By.NAME, "phone").send_keys("2234567890")
    driver.find_element(By.NAME, "website").send_keys("https://app.multifestns.ca/applications")


    driver.find_element(By.XPATH,
                        "//a[normalize-space()='Read More']").click()
    driver.find_element(By.NAME, "applicant_name").send_keys("okaya")
    driver.find_element(By.XPATH,
                        "//div[@class='rizzui-checkbox-root flex flex-col']//*[@class='rizzui-checkbox-icon peer-checked:opacity-100 absolute opacity-0 top-0 left-0 text-primary-foreground h-6 w-6']").click()
    driver.find_element(By.XPATH, "//button[@type='submit']").click()
    time.sleep(5)
    driver.quit()
