import pytest
import allure
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

@pytest.fixture(scope="function")
def driver():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    yield driver
    driver.quit()

@allure.feature("Login Functionality")
class TestLogin:

    @allure.story("Successful login with standard user")
    def test_successful_login(self, driver):
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)
        login_page.open()
        login_page.enter_username("standard_user")
        login_page.enter_password("secret_sauce")
        login_page.click_login()
        assert inventory_page.is_loaded(), "Inventory page not loaded after successful login"
        assert "Products" in driver.page_source, "Products title not displayed"

    @allure.story("Login with invalid password")
    def test_invalid_password(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.enter_username("standard_user")
        login_page.enter_password("wrong_password")
        login_page.click_login()
        assert login_page.is_error_displayed(), "Error message not displayed"
        assert "Username and password do not match" in login_page.get_error_message()
        assert driver.current_url == login_page.url, "URL changed unexpectedly"

    @allure.story("Login with locked out user")
    def test_locked_out_user(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.enter_username("locked_out_user")
        login_page.enter_password("secret_sauce")
        login_page.click_login()
        assert login_page.is_error_displayed(), "Error message not displayed"
        assert "Sorry, this user has been locked out" in login_page.get_error_message()
        assert driver.current_url == login_page.url, "URL changed unexpectedly"

    @allure.story("Login with empty fields")
    def test_empty_fields(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.click_login()
        assert login_page.is_error_displayed(), "Error message not displayed"
        assert "Username is required" in login_page.get_error_message()
        assert driver.current_url == login_page.url, "URL changed unexpectedly"

    @allure.story("Login with performance glitch user")
    def test_performance_glitch_user(self, driver):
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)
        login_page.open()
        login_page.enter_username("performance_glitch_user")
        login_page.enter_password("secret_sauce")
        login_page.click_login()
        # Увеличиваем таймаут для возможных задержек
        assert inventory_page.is_loaded(), "Inventory page not loaded despite potential delays"
        assert "Products" in driver.page_source, "Products title not displayed"