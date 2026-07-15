from selenium.webdriver.common.by import By


class QuestionsLocators:
    QUESTION = [By.XPATH, "(.//div[@class='accordion__button'])[{}]"]
    ANSWER = [By.XPATH, "(.//div[@class='accordion__panel'])[{}]"]
    FAQ = [By.XPATH, "//div[@class='accordion']"]
