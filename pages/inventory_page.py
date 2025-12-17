from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class InventoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = "https://www.saucedemo.com/inventory.html"
        self.title = (By.CLASS_NAME, "title")  # Элемент с текстом "Products"

    def is_loaded(self):
        WebDriverWait(self.driver, 10).until(EC.url_to_be(self.url))
        return self.driver.current_url == self.url and self.is_title_displayed()

    def is_title_displayed(self):
        try:
            return WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(self.title)).is_displayed()
        except:
            return False