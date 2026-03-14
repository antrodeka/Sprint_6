import allure

import pytest
from variables import OrderTestData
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
        page = OrderPage()
        page.open_page(driver_firefox)
        getattr(page, button_method)(driver_firefox)
        page.rent_order(driver_firefox, **data_order)
        text = page.confirmation_window(driver_firefox)
        assert 'Заказ оформлен' in text
