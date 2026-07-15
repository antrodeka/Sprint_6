import allure
import pytest

from variables import QuestionsAnswers, URL_MAIN_PAGE
from pages.questions_page import QuestionsPage


@allure.feature("Вопросы и ответы")
@allure.title("Проверка корректности ответов")
class TestQuestions:
    @pytest.mark.parametrize('index, answer',
                             QuestionsAnswers.QUESTIONS_ANSWERS_LIST)
    def test_questions_answers(self, driver_firefox, index, answer):
        self.driver = driver_firefox
        self.driver.get(URL_MAIN_PAGE)
        que_page = QuestionsPage(self.driver)
        que_page.scroll_to_questions()
        que_page.get_question(index)
        answer_text = que_page.get_answer(index)
        assert answer_text == answer
