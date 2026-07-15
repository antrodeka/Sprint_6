import allure

from locators.questions_locators import QuestionsLocators
from pages.base_page import BasePage


class QuestionsPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Скролл до раздела 'Вопросы'")
    def scroll_to_questions(self):
        element = self.find_element(QuestionsLocators.FAQ)
        self.js_scroll_into_view(element)

    @allure.step("Раскрытие вопроса")
    def get_question(self, index):
        question_locator = (QuestionsLocators.QUESTION[0],
                            QuestionsLocators.QUESTION[1].format(index))
        self.click_when_clickable(question_locator)

    @allure.step("Извлечение ответа")
    def get_answer(self, index):
        answers_locator = (QuestionsLocators.ANSWER[0],
                           QuestionsLocators.ANSWER[1].format(index))
        answers = self.find_element(answers_locator)
        return answers.text
