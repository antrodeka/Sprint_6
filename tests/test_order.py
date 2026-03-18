import allure

import pytest
from variables import OrderTestData, URL_MAIN_PAGE
from pages.order_page import OrderPage


class TestOrderPage:
    @allure.title(
            'Проверка позитивного сценария'
            'заказа самоката с двумя наборами данных')
    @pytest.mark.parametrize(
        'button_method, data_order',
        [('click_head_oreder_button', OrderTestData.TEST_DATA_1),
         ('click_center_order_button', OrderTestData.TEST_DATA_2)])
    def test_make_an_order(self, driver_firefox, data_order, button_method):
        self.driver = driver_firefox
        self.driver.get(URL_MAIN_PAGE)
        order_page = OrderPage(self.driver)
        getattr(order_page, button_method)()
        order_page.rent_order(**data_order)
        text = order_page.confirmation_window()
        assert 'Заказ оформлен' in text
