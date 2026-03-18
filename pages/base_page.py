import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Поиск элемента")
    def find_element(self, locator):
        return self.driver.find_element(*locator)

    @allure.step("Клик по элементу")
    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    @allure.step("Переключаемся на новое окно браузера")
    def switch_to_new_window(self):
        self.driver.switch_to.window(self.driver.window_handles[1])

    def wait_page_load(self, url):
        WebDriverWait(self.driver, 10).until(
            EC.url_to_be(url))

    @allure.step("Ввод текста в поле")
    def send_keys(self, locator, input_text):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(input_text)

    @allure.step("Получение текста элемента")    
    def get_text(self, locator):
        element = self.find_element(locator)
        return element.text

    @allure.step("Кликаем по элементу, когда он станет кликабельным")
    def click_when_clickable(self, locator, timeout=20):
        element = WebDriverWait(
            self.driver, timeout).until(EC.element_to_be_clickable(locator))
        element.click()

    @allure.step("Получение текущего URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Клик по элементу")
    def js_click(self, element):
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Скролл до элемента")
    def js_scroll_into_view(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
