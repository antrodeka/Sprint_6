from selenium.webdriver.common.by import By


class OrderLocators:

    ORDER_BUTTON_HEAD = [
        By.XPATH, 
        "//div[contains(@class,'Header_Nav')]//button[text()='Заказать']"]
    ORDER_BUTTON_CENTER = [
        By.XPATH,
        "//div[contains(@class,'Home_FinishButton')]//button[text()='Заказать']"]

    FIRST_NAME = [By.XPATH, "//input[contains(@placeholder, 'Имя')]"]
    LAST_NAME = [By.XPATH, "//input[contains(@placeholder, 'Фамилия')]"]
    ADDRESS = [
        By.XPATH,
        "//input[contains(@placeholder, 'Адрес: куда привезти заказ')]"]
    METRO = [By.XPATH, "//input[@placeholder='* Станция метро']"]
    LIST_STATION = [By.XPATH, "//li[@data-index='0']"]
    TELEPHON = [By.XPATH, "//input[contains(@placeholder, 'Телефон')]"]
    BUTTON_NEXT = [By.XPATH, ".//button[text()='Далее']"]

    DATE_DELIVERY = [
        By.XPATH, "//input[@placeholder='* Когда привезти самокат']"]
    RENT_TIME = [By.XPATH, '//div[text()="* Срок аренды"]']
    SELECT_RENT_TIME = [By.XPATH, '//div[text()="{}"]']
    BLACK_COLOR_CHECKBOX = [By.XPATH, '//label[@for="black"]']
    GREY_COLOR_CHECKBOX = [By.XPATH, '//label[@for="grey"]']
    COMMENT = [By.XPATH, "//input[@placeholder='Комментарий для курьера']"]
    ORDER_BUTTON = [
        By.XPATH,
        '//div[@class="Order_Buttons__1xGrp"]/button[text()="Заказать"]']

    YES_BUTTON = [By.XPATH, ".//button[text()='Да']"]
    ORDER_COMPLETED = [By.XPATH, '//div[contains(text(), "Заказ оформлен")]']
