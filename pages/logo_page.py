import allure

from variables import URL_DZEN
from locators.logo_locators import LogoLocators
from locators.order_locators import OrderLocators
from pages.base_page import BasePage


class LogoPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Нажатие на логотип 'Самокат'")
    def click_samocat_logo(self):
        self.click(LogoLocators.LOGO_SAMOCAT)

    @allure.step("Нажатие на логотип 'Яндекс'")
    def click_yandex_logo(self):
        self.click(LogoLocators.LOGO_YANDEX)

    @allure.step("Нажатие на кнопку 'Заказать'")
    def click_order_button(self):
        self.click(OrderLocators.ORDER_BUTTON_HEAD)

    @allure.step("Переключение на соседнюю вкладку")
    def switching_to_the_tab(self):
        self.switch_to_new_window()

    @allure.step("Ожидание загрузки страницы Дзен")
    def wait_for_page_load(self):
        self.wait_page_load(URL_DZEN)

    @allure.step("Извлечение текущей ссылки'")
    def get_url(self):
        return self.get_current_url()
