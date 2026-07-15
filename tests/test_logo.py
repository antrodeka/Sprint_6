import allure

from pages.logo_page import LogoPage
from variables import URL_MAIN_PAGE


class TestLogo:

    @allure.title(
            'Проверка перехода на главную страницу по клику на лого "Самокат"')
    def test_dzen_page_open(self, driver_firefox):
        self.driver = driver_firefox
        self.driver.get(URL_MAIN_PAGE)
        logo_page = LogoPage(self.driver)
        logo_page.click_yandex_logo()
        logo_page.switching_to_the_tab()
        logo_page.wait_for_page_load()
        assert 'dzen' in logo_page.get_url()

    @allure.title('Проверка перехода на Дзен по клику на лого "Яндекс"')
    def test_samocat_page_open(self, driver_firefox):
        self.driver = driver_firefox
        self.driver.get(URL_MAIN_PAGE)
        logo_page = LogoPage(self.driver)
        logo_page.click_order_button()
        logo_page.click_samocat_logo()
        assert logo_page.get_url() == URL_MAIN_PAGE
