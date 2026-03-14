import allure
import pytest

from variables import QuestionsAnswers
from pages.questions_page import QuestionsPage


@allure.feature("Вопросы и ответы")
@allure.title("Проверка корректности ответов")
class TestQuestions:
    @pytest.mark.parametrize('index, answer',
                             QuestionsAnswers.QUESTIONS_ANSWERS_LIST)
    def test_questions_answers(self, driver_firefox, index, answer):
        page = QuestionsPage()
        page.open_page(driver_firefox)
        page.scroll_to_questions(driver_firefox)
        page.get_question(driver_firefox, index)
        answer_text = page.get_answer(driver_firefox, index)
        assert answer_text == answer
