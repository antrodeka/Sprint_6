import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

from variables import URL_MAIN_PAGE, URL_DZEN
from locators.logo_locators import LogoLocators
from locators.order_locators import OrderLocators


class LogoPage:
    @allure.step("Открытие главной страницы")
    def open_page(self, driver_firefox):
        driver_firefox.get(URL_MAIN_PAGE)

    @allure.step("Нажатие на логотип 'Самокат'")
    def click_samocat_logo(self, driver_firefox):
        driver_firefox.find_element(*LogoLocators.LOGO_SAMOCAT).click()

    @allure.step("Нажатие на логотип 'Яндекс'")
    def click_yandex_logo(self, driver_firefox):
        driver_firefox.find_element(*LogoLocators.LOGO_YANDEX).click()

    @allure.step("Нажатие на кнопку 'Заказать'")
    def click_order_button(self, browser):
        browser.find_element(*OrderLocators.ORDER_BUTTON_HEAD).click()

    @allure.step("Переключение на соседнюю вкладку")
    def switching_to_the_tab(self, driver_firefox):
        driver_firefox.switch_to.window(driver_firefox.window_handles[1])

    @allure.step("Ожидание загрузки страницы Дзен")
    def wait_for_page_load(self, driver_firefox):
        WebDriverWait(driver_firefox, 10).until(
            expected_conditions.url_to_be(URL_DZEN))

    @allure.step("Извлечение текущей ссылки'")
    def get_current_url(self, driver_firefox):
        return driver_firefox.current_url
