
import random
import re
import time
import logging
import traceback
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    StaleElementReferenceException,
    ElementClickInterceptedException,
    NoSuchElementException,
    TimeoutException,
    WebDriverException,
)

# -------- CONFIG ----------
EMAIL = "sachinchauhan.netmaxims+115@gmail.com"
PASSWORD = "6c1O#5m>"
POSITIONS_TO_PICK = 2
MAX_SHIFTS_PER_POSITION = 2
WAIT_SECONDS = 15
KEEP_BROWSER_OPEN_FOR_DEBUG = False  # set True to not quit the browser at the end for inspection
# --------------------------

# logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

options = webdriver.ChromeOptions()
# options.add_argument("--headless=new")  # enable if you want headless (but debug headed first)
driver = webdriver.Chrome(options=options)
driver.maximize_window()
wait = WebDriverWait(driver, WAIT_SECONDS)


def take_debug_screenshot(name_prefix="debug"):
    try:
        path = f"{name_prefix}_{int(time.time())}.png"
        driver.save_screenshot(path)
        logging.info("Saved screenshot: %s", path)
    except Exception as e:
        logging.exception("Could not save screenshot: %s", e)


def wait_and_click(locator_tuple, timeout=WAIT_SECONDS, tries=3, scroll=True):
    """
    locator_tuple e.g. (By.XPATH, "//button[...]")
    Tries multiple times, scrolls into view, then clicks; falls back to JS click.
    """
    for attempt in range(tries):
        try:
            el = WebDriverWait(driver, timeout).until(EC.element_to_be_clickable(locator_tuple))
            if scroll:
                driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", el)
                time.sleep(0.15)
            el.click()
            return True
        except (StaleElementReferenceException, ElementClickInterceptedException, WebDriverException) as e:
            logging.debug("click attempt %s failed for %s: %s", attempt + 1, locator_tuple, e)
            time.sleep(0.4)
            continue
        except TimeoutException:
            logging.debug("element not clickable for locator %s", locator_tuple)
            break

    # final fallback: try to find element and JS click
    try:
        el = driver.find_element(*locator_tuple)
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", el)
        driver.execute_script("arguments[0].click();", el)
        return True
    except Exception as e:
        logging.exception("Final JS-click fallback failed for %s: %s", locator_tuple, e)
        return False


def login():
    logging.info("Opening login page...")
    driver.get("https://app.multifestns.ca/volunteer/auth/sign-in")
    # email
    try:
        email = wait.until(EC.visibility_of_element_located(
            (By.XPATH, "//input[@type='email' or @name='email' or contains(@placeholder,'email') or contains(@placeholder,'Email')]")
        ))
    except TimeoutException:
        raise RuntimeError("Email input not found - update selector or the page changed.")
    email.clear()
    email.send_keys(EMAIL)

    # password
    try:
        pwd = wait.until(EC.visibility_of_element_located(
            (By.XPATH, "//input[@type='password' or @name='password' or contains(@placeholder,'Password') or contains(@placeholder,'password')]")
        ))
    except TimeoutException:
        raise RuntimeError("Password input not found - update selector or the page changed.")
    pwd.clear()
    pwd.send_keys(PASSWORD)

    # try clicking submit
    submit_candidates = [
        (By.XPATH, "//button[@type='submit']"),
        (By.XPATH, "//button[contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'sign in')]"),
        (By.XPATH, "//button[contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'sign')]"),
        (By.XPATH, "//button[contains(.,'Sign')]"),
    ]
    for loc in submit_candidates:
        if wait_and_click(loc, timeout=8):
            logging.info("Clicked a submit button: %s", loc)
            # wait for some indication of logged-in state (replace with a known post-login element if possible)
            time.sleep(1.0)
            return True

    # if none clicked, capture page for debugging
    take_debug_screenshot("login_failed")
    raise RuntimeError("Could not find login/submit button — update selector.")


def open_positions_page():
    # try left nav item
    try:
        nav = wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//span[contains(.,'Volunteer Position') or contains(.,'Volunteer Positions') or contains(.,'Volunteer position')]")
        ))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", nav)
        time.sleep(0.2)
        nav.click()
        logging.info("Clicked Volunteer Position nav.")
        return
    except Exception:
        logging.debug("Primary nav selector failed; trying fallback link...")
    # fallback link
    try:
        nav = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[.//span[contains(.,'Volunteer Position')]]")))
        nav.click()
        return
    except Exception as e:
        take_debug_screenshot("open_positions_failed")
        logging.exception("Could not navigate to Volunteer Position automatically: %s", e)
        raise


def select_shifts_for_one_position():
    """
    More robust shift-selection:
    - find candidate "Choose shifts" buttons
    - click one (random)
    - detect modal/drawer
    - find checkbox inputs inside modal and select up to MAX_SHIFTS_PER_POSITION
    - click confirm and wait for modal to disappear
    """
    # gather choose-shifts buttons
    buttons_xpath = "//button[contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'choose shifts') or contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'choose shift')]"
    try:
        all_buttons = wait.until(EC.presence_of_all_elements_located((By.XPATH, buttons_xpath)))
    except TimeoutException:
        logging.info("No 'Choose shifts' buttons found on the page.")
        return False

    # filter visible & enabled
    candidates = [b for b in all_buttons if b.is_displayed() and b.is_enabled()]
    if not candidates:
        logging.info("No clickable 'Choose shifts' buttons available.")
        return False

    # choose one randomly and click
    btn = random.choice(candidates)
    try:
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
        time.sleep(0.2)
        btn.click()
    except Exception:
        if not wait_and_click((By.XPATH, "(" + buttons_xpath + ")[1]")):
            logging.exception("Failed clicking chosen position button.")
            return False

    # detect the modal/drawer - try to get the newest dialog/aside that is visible
    try:
        # find all likely modal-like containers and pick the visible one that is last in DOM order
        possible = wait.until(EC.presence_of_all_elements_located(
            (By.XPATH, "//aside | //div[contains(@class,'drawer') or contains(@class,'overlay') or contains(@role,'dialog') or contains(@class,'modal')]")
        ))
        # prefer visible and displayed
        modal = None
        for el in reversed(possible):
            try:
                if el.is_displayed():
                    modal = el
                    break
            except StaleElementReferenceException:
                continue
        if modal is None:
            raise TimeoutException("No visible modal found.")
    except TimeoutException:
        logging.exception("Shift panel/modal did not open.")
        take_debug_screenshot("modal_fail")
        return False

    # find checkbox inputs inside modal (prefer inputs; labels vary)
    try:
        inputs = modal.find_elements(By.XPATH, ".//input[@type='checkbox']")
    except Exception:
        inputs = []

    available = []
    for inp in inputs:
        try:
            if not inp.is_enabled():
                continue
            # ensure visible (sometimes input itself is hidden but label is visible)
            # find a clickable label or fallback to the input element itself
            clickable = None
            try:
                lab = inp.find_element(By.XPATH, "./ancestor::label[1]")
                if lab.is_displayed():
                    clickable = lab
            except NoSuchElementException:
                clickable = None
            if clickable is None:
                # maybe a sibling label
                try:
                    sib = inp.find_element(By.XPATH, "following-sibling::label[1]")
                    if sib.is_displayed():
                        clickable = sib
                except Exception:
                    clickable = None
            # final fallback: use input if visible
            if clickable is None:
                if inp.is_displayed():
                    clickable = inp
                else:
                    continue

            # optional textual check: avoid if label text suggests "full" but don't rely on it alone
            txt = ""
            try:
                txt = clickable.text.lower()
            except Exception:
                txt = ""
            if "full" in txt or "filled" in txt or "no spots" in txt or "unavailable" in txt:
                continue

            available.append((inp, clickable))
        except StaleElementReferenceException:
            continue

    if not available:
        logging.info("No available shifts in this position (or UI pattern differs). Trying to close modal.")
        # try to close modal if possible
        try:
            close_buttons = modal.find_elements(By.XPATH, ".//button[contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'close') or contains(.,'Cancel') or @aria-label='Close']")
            if close_buttons:
                safe = close_buttons[0]
                try:
                    safe.click()
                except Exception:
                    driver.execute_script("arguments[0].click();", safe)
        except Exception:
            pass
        return False

    to_pick = random.randint(1, min(MAX_SHIFTS_PER_POSITION, len(available)))
    chosen = random.sample(available, to_pick)
    for inp, clickable in chosen:
        try:
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", clickable)
            time.sleep(0.2)
            # prefer clicking the label (clicking label toggles input), else click input
            try:
                clickable.click()
            except Exception:
                driver.execute_script("arguments[0].click();", clickable)
            time.sleep(0.2)
        except Exception as e:
            logging.exception("Failed to click shift label: %s", e)

    # click Confirm/Submit inside modal - many possible labels, so try a few heuristics
    confirm_xpaths = [
        ".//button[@type='submit']",
        ".//button[contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'confirm')]",
        ".//button[contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'save')]",
        ".//button[contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'book')]",
        ".//button[contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'sign up')]",
        ".//button[contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'ok')]",
    ]
    clicked_confirm = False
    for xp in confirm_xpaths:
        try:
            btns = modal.find_elements(By.XPATH, xp)
            for b in btns:
                if b.is_displayed() and b.is_enabled():
                    try:
                        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", b)
                        b.click()
                        clicked_confirm = True
                        break
                    except Exception:
                        try:
                            driver.execute_script("arguments[0].click();", b)
                            clicked_confirm = True
                            break
                        except Exception:
                            continue
            if clicked_confirm:
                break
        except StaleElementReferenceException:
            continue

    if not clicked_confirm:
        # global fallback: any button with 'confirm' text
        try:
            if wait_and_click((By.XPATH, "//button[contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'confirm')]"), timeout=4):
                clicked_confirm = True
        except Exception:
            clicked_confirm = False

    if not clicked_confirm:
        logging.exception("Could not locate Confirm button in modal.")
        take_debug_screenshot("confirm_not_found")
        return False

    # wait until modal disappears (or becomes stale)
    try:
        WebDriverWait(driver, 8).until(EC.staleness_of(modal))
    except Exception:
        # as fallback, wait for modal to become invisible
        try:
            WebDriverWait(driver, 6).until(EC.invisibility_of_element_located((By.XPATH, ".//aside | //div[contains(@class,'drawer') or contains(@role,'dialog') or contains(@class,'modal')]")))
        except Exception:
            logging.debug("Modal did not close promptly after confirm. Continuing anyway.")

    time.sleep(0.5)
    return True


def main():
    try:
        login()
        open_positions_page()
        time.sleep(1.0)

        picked = 0
        attempts = 0
        while picked < POSITIONS_TO_PICK and attempts < POSITIONS_TO_PICK * 6:
            attempts += 1
            success = select_shifts_for_one_position()
            if success:
                picked += 1
                logging.info("Picked %s/%s positions.", picked, POSITIONS_TO_PICK)
            else:
                logging.info("This position had no available shifts or action failed; trying another position...")
            time.sleep(0.8)

        if picked == 0:
            logging.warning("No positions were successfully booked. Inspect page structure and selectors.")
        else:
            logging.info("Done — selected shifts for %s positions.", picked)
    except Exception:
        logging.exception("Unhandled exception in main:")
        take_debug_screenshot("unhandled_exception")
    finally:
        if KEEP_BROWSER_OPEN_FOR_DEBUG:
            logging.info("Keeping browser open for debugging (KEEP_BROWSER_OPEN_FOR_DEBUG=True).")
        else:
            time.sleep(1.2)
            try:
                driver.quit()
            except Exception:
                pass


if __name__ == "__main__":
    main()
