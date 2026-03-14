import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from locators.questions_locators import QuestionsLocators
from variables import URL_MAIN_PAGE


class QuestionsPage:
    @allure.step("Открытие главной страницы")
    def open_page(self, driver_firefox):
        driver_firefox.get(URL_MAIN_PAGE)

    @allure.step("Скролл до раздела 'Вопросы'")
    def scroll_to_questions(self, driver_firefox):
        element = driver_firefox.find_element(*QuestionsLocators.FAQ)
        driver_firefox.execute_script("arguments[0].scrollIntoView();",
                                      element)

    @allure.step("Извлечение и раскрытие вопроса")
    def get_question(self, driver_firefox, index):
        question_locator = (QuestionsLocators.QUESTION[0],
                            QuestionsLocators.QUESTION[1].format(index))
        question = WebDriverWait(driver_firefox, 3).until(
            expected_conditions.element_to_be_clickable(question_locator))
        question.click()
        return question.text

    @allure.step("Извлечение ответа")
    def get_answer(self, driver_firefox, index):
        answers_locator = (QuestionsLocators.ANSWER[0],
                           QuestionsLocators.ANSWER[1].format(index))
        answers = driver_firefox.find_element(*answers_locator)
        return answers.text
