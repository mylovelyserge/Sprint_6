import pytest
import allure

from pages.main_page import MainPage
from pages.order_page import OrderPage
from test_data import ORDER_SCENARIOS, Config


@allure.feature("Заказ самоката")
class TestOrder:

    @allure.story("Позитивный сценарий оформления заказа")
    @pytest.mark.parametrize("entry_point,order_data", ORDER_SCENARIOS, ids=["top_btn", "bottom_btn"])
    def test_full_order_flow(self, driver, entry_point, order_data):
        main = MainPage(driver)
        main.close_cookie_banner()

        with allure.step(f"Нажимаем кнопку «Заказать» ({entry_point})"):
            if entry_point == "top":
                main.click_order_button_header()
            else:
                main.click_order_button_bottom()

        order = OrderPage(driver)

        with allure.step("Заполняем шаг 1: данные о получателе"):
            order.fill_step1(
                first_name=order_data.first_name,
                last_name=order_data.last_name,
                address=order_data.address,
                metro=order_data.metro,
                phone=order_data.phone,
            )
            order.click_next()

        with allure.step("Заполняем шаг 2: параметры аренды"):
            order.fill_step2(
                rental=order_data.rental,
                color=order_data.color,
                comment=order_data.comment,
            )

        with allure.step("Подтверждаем заказ"):
            order.click_order()
            order.confirm_order()

        with allure.step("Проверяем, что появилось окно об успешном создании заказа"):
            assert order.is_success_modal_shown(), "Модальное окно 'Заказ оформлен' не отображается"

    @allure.story("Логотип Самоката ведёт на главную страницу")
    def test_logo_scooter_navigates_to_main(self, driver):
        main = MainPage(driver)
        main.close_cookie_banner()

        with allure.step("Переходим на страницу заказа"):
            main.click_order_button_header()

        with allure.step("Кликаем на логотип Самоката"):
            main.click_logo_scooter()

        with allure.step("Проверяем, что открылась главная страница"):
            assert main.get_current_url() == Config.BASE_URL, (
                f"Ожидали URL {Config.BASE_URL}, получили {main.get_current_url()}"
            )

    @allure.story("Логотип Яндекса открывает новую вкладку")
    def test_logo_yandex_opens_new_tab(self, driver):
        main = MainPage(driver)
        main.close_cookie_banner()

        with allure.step("Кликаем на логотип Яндекса"):
            new_handle = main.click_logo_yandex()

        with allure.step("Переключаемся на новую вкладку и ждём загрузки"):
            main.switch_to_window(new_handle)
            main.wait_for_url_not_blank()

        with allure.step("Проверяем, что открылся сайт Яндекса"):
            current_url = main.get_current_url()
            assert "ya.ru" in current_url or "yandex" in current_url, (
                f"Ожидали ya.ru или yandex в URL, получили: {current_url}"
            )
