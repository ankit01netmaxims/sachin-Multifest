from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from datetime import datetime
from selenium.common.exceptions import NoSuchElementException


driver = webdriver.Chrome()
driver.get("https://app.multifestns.ca/application/")

driver.maximize_window()

performer = driver.find_element(By.XPATH, '/html/body/main/div/div[2]/ul/li[3]/a').click()

name = driver.find_element(By.NAME, "full_name").send_keys("Alisha Smith")

email = driver.find_element(By.NAME, "main_email").send_keys("sachinchauhan.netmaxims+336@gmail.com")

confirm_email = driver.find_element(By.NAME, "confirm_email_address2").send_keys("sachinchauhan.netmaxims+336@gmail.com")

phone = driver.find_element(By.NAME, "main_phone").send_keys(8906040973)

Next = driver.find_element(By.XPATH , "/html/body/main/div/div[2]/div/div/footer/button").click()

time.sleep(5)

Name_of_Performer = driver.find_element(By.NAME, "band_name").send_keys("okaya")
people_are_in_your_performance = driver.find_element(By.NAME, "people_performance").send_keys(7)
Next_1 = driver.find_element(By.XPATH, "/html/body/main/div/div[2]/div/div/footer/button[2]").click()

time.sleep(2)

Artist_Classification = driver.find_element(By.XPATH, "//input[@value='2']").click()
describes_your_performance = driver.find_element(By.XPATH, "//span[normalize-space()='Choir']").click()
performance = driver.find_element(By.NAME, "performance").send_keys("05:00")
stage = driver.find_element(By.NAME, "stage").send_keys("07:00")
Next_3 = driver.find_element(By.XPATH, "/html/body/main/div/div[2]/div/div/footer/button[2]").click()
time.sleep(4)

minimum_fee = driver.find_element(By.NAME, "minimum_fee").send_keys(700)
next_4 = driver.find_element(By.XPATH, "/html/body/main/div/div[2]/div/div/footer/button[2]").click()

time.sleep(2)

person_payment = driver.find_element(By.NAME, "person_dealing").send_keys("Brad Pitt")
phone_dealing = driver.find_element(By.NAME, "phone_dealing").send_keys(6045548592)
cheque = driver.find_element(By.NAME, "cheque").send_keys("Alisha Smith")
street_address = driver.find_element(By.NAME, "street_address").send_keys("Union Street")
city = driver.find_element(By.NAME, "city").send_keys("Vancouver")
state = driver.find_element(By.NAME, "state").send_keys("British Columbia")
zip_code = driver.find_element(By.NAME, "zip_code").send_keys(76543)
email_address = driver.find_element(By.NAME, "email_address").send_keys("aslishasmith@gmail.com")
confirm_email_address = driver.find_element(By.NAME, "confirm_email_address").send_keys("aslishasmith@gmail.com")
next_5 = driver.find_element(By.XPATH, "/html/body/main/div/div[2]/div/div/footer/button[2]").click()
time.sleep(3)


located = driver.find_element(By.XPATH, '//*[@id="rhf-5"]/div[2]/div/div/div/div[3]/label/input').click()
next_6 = driver.find_element(By.XPATH, "/html/body/main/div/div[2]/div/div/footer/button[2]").click()

next_7 = driver.find_element(By.XPATH, "/html/body/main/div/div[2]/div/div/footer/button[2]").click()

video_link = driver.find_element(By.NAME, "new_video_links").send_keys("www.youtube.com")
Add = driver.find_element(By.XPATH, "//*[@id='rhf-7']/div[3]/div[1]/button").click()
next_8 = driver.find_element(By.XPATH, "/html/body/main/div/div[2]/div/div/footer/button[2]").click()
time.sleep(3)

culture = driver.find_element(By.NAME, "culture").send_keys(
    "Our organization promotes a culture of collaboration, innovation, and accountability. "
    "We believe in transparent communication, continuous learning, and empowering every team member "
    "to take ownership of their work. Diversity and inclusion are at the heart of our values."
)

culture_history = driver.find_element(By.NAME, "culture_history").send_keys(
    "Since our founding in 2010, the company has evolved from a small tech startup into a global software provider. "
    "Over the years, we’ve maintained our core values of teamwork and integrity while adapting to changing "
    "technological trends and expanding our service offerings across multiple countries."
)

performance_detail = driver.find_element(By.NAME, "performance_detail").send_keys(
    "Performance is evaluated through a balanced scorecard approach that includes project delivery metrics, "
    "customer feedback, innovation contributions, and teamwork effectiveness. Regular performance reviews help "
    "employees align their goals with the organization’s objectives."
)

introduced_stage = driver.find_element(By.NAME, "introduced_stage").send_keys(
    "The new performance management framework was introduced during Q2 2023 across all departments. "
    "Initial rollout focused on training managers and employees to adopt data-driven evaluation methods, "
    "with full implementation completed by the end of Q4 2023."
)

click_in = driver.find_element(By.XPATH, "//*[@id='rhf-8']/div[2]/div[5]/div/div/div/label/input").click()
next_9 = driver.find_element(By.XPATH, "/html/body/main/div/div[2]/div/div/footer/button[2]").click()

time.sleep(3)

stage_plot = driver.find_element(By.XPATH, "//*[@id='rhf-9']/div[2]/div[1]/div[1]/div/div[1]/label/input").click()


time.sleep(9)
# upload_stage_plot = driver.find_element(By.XPATH, "//*[@id='rhf-9']/div[2]/div[1]/div[2]/div/div/label/svg/path[1]")
# upload_stage_plot.send_keys("/Users/netmaximstechnologies/Downloads/intelelectric-logo.png")

time.sleep(5)

audio_tracks = driver.find_element(By.XPATH, "//*[@id='rhf-9']/div[2]/div[2]/div/div/div[2]/label/input").click()
stage_team = driver.find_element(By.NAME, "stage_team").send_keys(
    "The stage team consists of cross-functional members from development, testing, and design units. "
    "They collaborate closely to ensure each project milestone is achieved efficiently, focusing on quality, "
    "innovation, and timely delivery. Regular stand-up meetings and sprint reviews help maintain alignment and transparency."
)

floor_mic = driver.find_element(By.XPATH, "//*[@id='rhf-9']/div[2]/div[4]/div/div/div[2]/label/input").click()
requirements = driver.find_element(By.NAME, "requirements").send_keys(
    "The project requires a scalable and secure web application with role-based access control, "
    "automated testing integration, and responsive UI design. Functional requirements include user registration, "
    "authentication, data analytics dashboard, and admin management panel. Non-functional requirements focus on "
    "performance optimization, API reliability, and system scalability."
)

chairs = driver.find_element(By.XPATH, "//*[@id='rhf-9']/div[2]/div[6]/div[1]/div/div[1]/label/input").click()

time.sleep(5)

performance_chair_count = driver.find_element(By.NAME, "performance_chair_count").send_keys(76)
next_10 = driver.find_element(By.XPATH, "/html/body/main/div/div[2]/div/div/footer/button[2]").click()

time.sleep(5)

indigenous = driver.find_element(By.NAME, "indigenous").send_keys(89)
womens = driver.find_element(By.NAME, "womens").send_keys(65)
lgbtqia2s = driver.find_element(By.NAME, "lgbtqia2s").send_keys(34)
multifest = driver.find_element(By.NAME, "multifest").send_keys(65)
under_year = driver.find_element(By.NAME, "under_year").send_keys(22)
next_11 = driver.find_element(By.XPATH, "/html/body/main/div/div[2]/div/div/footer/button[2]").click()

time.sleep(6)


media_release = driver.find_element(By.XPATH, "//*[@id='rhf-11']/div[2]/div[2]/div/div/div/label/input").click()
environment = driver.find_element(By.XPATH, "//*[@id='rhf-11']/div[2]/div[3]/div[2]/div/div/label/input").click()
policy = driver.find_element(By.XPATH, "//*[@id='rhf-11']/div[2]/div[4]/div[1]/p[3]/div[1]/div/div/label/input").click()
term_accept = driver.find_element(By.NAME, "term_accept_name").send_keys("abcd")
i_agree = driver.find_element(By.XPATH, "//*[@id='rhf-11']/div[2]/div[4]/div[3]/div/div/label/input").click()
submit = driver.find_element(By.XPATH, "/html/body/main/div/div[2]/div/div/footer/button[2]").click()

time.sleep(8)

driver.quit()