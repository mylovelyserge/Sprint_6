import pytest
import allure

from pages.main_page import MainPage
from test_data import FAQ_PARAMS


@allure.feature("Вопросы о важном")
class TestFAQ:

    @allure.story("Раскрытие ответа при клике на стрелку вопроса")
    @pytest.mark.parametrize("question,expected_answer", FAQ_PARAMS)
    def test_faq_accordion_opens(self, driver, question, expected_answer):
        page = MainPage(driver)
        page.close_cookie_banner()

        with allure.step(f"Кликаем на вопрос: «{question}»"):
            page.click_faq_question(question)

        with allure.step("Проверяем, что ответ содержит ожидаемый текст"):
            answer = page.get_faq_answer_text(question)
            assert expected_answer in answer, (
                f"Ожидали «{expected_answer}» в ответе, получили: «{answer}»"
            )
