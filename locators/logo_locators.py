from selenium.webdriver.common.by import By


class LogoLocators:
    LOGO_YANDEX = (By.XPATH, '//a[contains(@class, "Header_LogoYandex")]')
    LOGO_SAMOCAT = (By.XPATH, '//a[contains(@class,"Header_LogoScooter")]')
