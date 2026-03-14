import allure

from locators.order_locators import OrderLocators
from variables import URL_MAIN_PAGE
from selenium.webdriver.common.keys import Keys


class OrderPage:

    @allure.step("Открытие главной страницы")
    def open_page(self, driver_firefox):
        driver_firefox.get(URL_MAIN_PAGE)

    @allure.step("Клик по кнопке Заказать в шапке")
    def click_head_oreder_button(self, driver_firefox):
        driver_firefox.find_element(*OrderLocators.ORDER_BUTTON_HEAD).click()

    @allure.step("Клик по кнопке Заказать в центре")
    def click_center_order_button(self, driver_firefox):
        element = driver_firefox.find_element(
            *OrderLocators.ORDER_BUTTON_CENTER)
        driver_firefox.execute_script("arguments[0].scrollIntoView(true);",
                                      element)
        driver_firefox.execute_script("arguments[0].click();", element)

    @allure.step("Заполнение поля 'Имя'")
    def user_name(self, driver_firefox, first_name):
        driver_firefox.find_element(
            *OrderLocators.FIRST_NAME).send_keys(first_name)

    @allure.step("Заполнение поля 'Фамилия'")
    def user_last_name(self, driver_firefox, last_name):
        driver_firefox.find_element(
            *OrderLocators.LAST_NAME).send_keys(last_name)

    @allure.step("Заполнение поля 'Адрес'")
    def user_address(self, driver_firefox, address):
        driver_firefox.find_element(*OrderLocators.ADDRESS).send_keys(address)

    @allure.step("Заполнение поля 'Метро'")
    def metro(self, driver_firefox, metro):
        driver_firefox.find_element(*OrderLocators.METRO).send_keys(metro)
        driver_firefox.find_element(*OrderLocators.LIST_STATION).click()

    @allure.step("Заполнение поля 'Телефон'")
    def user_phone(self, driver_firefox, phone):
        driver_firefox.find_element(*OrderLocators.TELEPHON).send_keys(phone)

    @allure.step("Клик по кнопке 'Далее' в форме информации о пользователе")
    def click_button_next(self, driver_firefox):
        driver_firefox.find_element(*OrderLocators.BUTTON_NEXT).click()

    @allure.step("Заполнение поля 'Дата доставки'")
    def date_of_delivery(self, driver_firefox, data):
        (driver_firefox.find_element(*OrderLocators.DATE_DELIVERY)
         .send_keys(data, Keys.ENTER))

    @allure.step("Заполнение поля 'Время аренды'")
    def rental_time(self, driver_firefox, day):
        driver_firefox.find_element(*OrderLocators.RENT_TIME).click()
        select_rent_time_locator = (OrderLocators.SELECT_RENT_TIME[0],
                                    OrderLocators.SELECT_RENT_TIME[1].format(
                                        day))
        driver_firefox.find_element(*select_rent_time_locator).click()

    @allure.step("Выбор цвета")
    def checkbox_color(self, driver_firefox, color):
        if color == 'чёрный жемчуг':
            driver_firefox.find_element(
                *OrderLocators.BLACK_COLOR_CHECKBOX).click()
        elif color == 'серая безысходность':
            driver_firefox.find_element(
                *OrderLocators.GREY_COLOR_CHECKBOX).click()

    @allure.step("Заполнение поля 'Комментарии к заказу'")
    def comment_for_courier(self, driver_firefox, comment):
        driver_firefox.find_element(*OrderLocators.COMMENT).send_keys(comment)

    @allure.step("Клик по кнопке 'Заказать'")
    def click_button_order(self, driver_firefox):
        driver_firefox.find_element(*OrderLocators.ORDER_BUTTON).click()

    @allure.step("Клик по кнопке 'Да' в окне подтверждения заказа")
    def click_button_confirmation(self, driver_firefox):
        driver_firefox.find_element(*OrderLocators.YES_BUTTON).click()

    @allure.step("Проверка текста в окне подтверждения заказа")
    def confirmation_window(self, driver_firefox):
        return driver_firefox.find_element(*OrderLocators.ORDER_COMPLETED).text

    @allure.step("Заполнение полей формы заказа")
    def rent_order(self,
                   driver_firefox, name, last_name, address, metro, telephone,
                   delivery_date, rent_days, colour, comment):
        self.user_name(driver_firefox, name)
        self.user_last_name(driver_firefox, last_name)
        self.user_address(driver_firefox, address)
        self.metro(driver_firefox, metro)
        self.user_phone(driver_firefox, telephone)
        self.click_button_next(driver_firefox)
        self.date_of_delivery(driver_firefox, delivery_date)
        self.rental_time(driver_firefox, rent_days)
        self.checkbox_color(driver_firefox, colour)
        self.comment_for_courier(driver_firefox, comment)
        self.click_button_order(driver_firefox)
        self.click_button_confirmation(driver_firefox)
        self.confirmation_window(driver_firefox)
