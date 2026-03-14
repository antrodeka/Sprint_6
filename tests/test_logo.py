import allure

from pages.logo_page import LogoPage
from variables import URL_MAIN_PAGE


class TestLogo:

    @allure.title(
            'Проверка перехода на главную страницу по клику на лого "Самокат"')
    def test_dzen_page_open(self, driver_firefox):
        page = LogoPage()
        page.open_page(driver_firefox)
        page.click_yandex_logo(driver_firefox)
        page.switching_to_the_tab(driver_firefox)
        page.wait_for_page_load(driver_firefox)
        url = page.get_current_url(driver_firefox)
        assert 'dzen' in url

    @allure.title('Проверка перехода на Дзен по клику на лого "Яндекс"')
    def test_samocat_page_open(self, driver_firefox):
        page = LogoPage()
        page.open_page(driver_firefox)
        page.click_order_button(driver_firefox)
        page.click_samocat_logo(driver_firefox)
        url = page.get_current_url(driver_firefox)
        assert url == URL_MAIN_PAGE
