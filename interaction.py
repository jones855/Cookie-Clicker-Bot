import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    StaleElementReferenceException,
    ElementClickInterceptedException
)

driver = webdriver.Chrome()
driver.get("https://ozh.github.io/cookieclicker/")

# Select English
english = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable(
        (By.XPATH, "//*[normalize-space()='English']")
    )
)
english.click()

# Accept cookie popup ONCE
try:
    cookie_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable(
            (By.CLASS_NAME, "cc_btn_accept_all")
        )
    )
    cookie_button.click()
except:
    pass


timeout = time.time() + 5

while True:

    # Click the big cookie
    try:
        driver.find_element(By.ID, "bigCookie").click()
    except StaleElementReferenceException:
        pass

    # Every 5 seconds
    if time.time() > timeout:

        # Get current cookies
        main_coins = int(
            driver.find_element(By.ID, "cookies")
            .text.split()[0]
            .replace(",", "")
        )

        # Get all products
        products = driver.find_elements(
            By.CSS_SELECTOR, "#products .product"
        )

        affordable_products = []

        for product in products:
            try:
                if "enabled" in product.get_attribute("class"):

                    price = int(
                        product.find_element(
                            By.CSS_SELECTOR, ".price"
                        ).text.replace(",", "")
                    )

                    if price <= main_coins:
                        affordable_products.append(
                            (price, product)
                        )

            except (StaleElementReferenceException, ValueError):
                continue

        # Buy most expensive affordable product
        if affordable_products:

            most_expensive = max(
                affordable_products,
                key=lambda x: x[0]
            )

            try:
                most_expensive[1].click()
            except (
                StaleElementReferenceException,
                ElementClickInterceptedException
            ):
                pass

        # Reset timer
        timeout = time.time() + 5