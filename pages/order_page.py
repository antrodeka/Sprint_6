import allure

from locators.order_locators import OrderLocators
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage


class OrderPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Клик по кнопке Заказать в шапке")
    def click_head_oreder_button(self):
        self.click(OrderLocators.ORDER_BUTTON_HEAD)

    @allure.step("Клик по кнопке Заказать в центре")
    def click_center_order_button(self):
        element = self.find_element(OrderLocators.ORDER_BUTTON_CENTER)
        self.js_scroll_into_view(element)
        self.js_click(element)

    @allure.step("Заполнение поля 'Имя'")
    def user_name(self, first_name):
        self.send_keys(OrderLocators.FIRST_NAME, first_name)

    @allure.step("Заполнение поля 'Фамилия'")
    def user_last_name(self, last_name):
        self.send_keys(OrderLocators.LAST_NAME, last_name)

    @allure.step("Заполнение поля 'Адрес'")
    def user_address(self, address):
        self.send_keys(OrderLocators.ADDRESS, address)

    @allure.step("Заполнение поля 'Метро'")
    def metro(self, metro):
        self.send_keys(OrderLocators.METRO, metro)
        self.click(OrderLocators.LIST_STATION)

    @allure.step("Заполнение поля 'Телефон'")
    def user_phone(self, phone):
        self.send_keys(OrderLocators.TELEPHON, phone)

    @allure.step("Клик по кнопке 'Далее' в форме информации о пользователе")
    def click_button_next(self):
        self.click(OrderLocators.BUTTON_NEXT)

    @allure.step("Заполнение поля 'Дата доставки'")
    def date_of_delivery(self, data):
        self.send_keys(OrderLocators.DATE_DELIVERY, data)
        self.send_keys(OrderLocators.DATE_DELIVERY, Keys.ENTER)

    @allure.step("Заполнение поля 'Время аренды'")
    def rental_time(self,  day):
        self.click(OrderLocators.RENT_TIME)
        select_rent_time_locator = (OrderLocators.SELECT_RENT_TIME[0],
                                    OrderLocators.SELECT_RENT_TIME[1].format(
                                        day))
        self.click(select_rent_time_locator)

    @allure.step("Выбор цвета")
    def checkbox_color(self, color):
        if color == 'чёрный жемчуг':
            self.click(OrderLocators.BLACK_COLOR_CHECKBOX)
        elif color == 'серая безысходность':
            self.click(OrderLocators.GREY_COLOR_CHECKBOX)

    @allure.step("Заполнение поля 'Комментарии к заказу'")
    def comment_for_courier(self, comment):
        self.send_keys(OrderLocators.COMMENT, comment)

    @allure.step("Клик по кнопке 'Заказать'")
    def click_button_order(self):
        self.click(OrderLocators.ORDER_BUTTON)

    @allure.step("Клик по кнопке 'Да' в окне подтверждения заказа")
    def click_button_confirmation(self):
        self.click(OrderLocators.YES_BUTTON)

    @allure.step("Проверка текста в окне подтверждения заказа")
    def confirmation_window(self):
        return self.get_text(OrderLocators.ORDER_COMPLETED)

    @allure.step("Заполнение полей формы заказа")
    def rent_order(self,
                   name, last_name, address, metro, telephone,
                   delivery_date, rent_days, colour, comment):
        self.user_name(name)
        self.user_last_name(last_name)
        self.user_address(address)
        self.metro(metro)
        self.user_phone(telephone)
        self.click_button_next()
        self.date_of_delivery(delivery_date)
        self.rental_time(rent_days)
        self.checkbox_color(colour)
        self.comment_for_courier(comment)
        self.click_button_order()
        self.click_button_confirmation()
        self.confirmation_window()
