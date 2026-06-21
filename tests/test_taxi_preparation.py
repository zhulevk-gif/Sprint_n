import allure

from test_data import ExpectedTexts, RouteModes


@allure.epic("Яндекс.Маршруты")
@allure.feature("Подготовка к заказу такси")
class TestTaxiPreparation:
    @allure.title("При переключении между Оптимальный и Быстрый меняется активный таб и пересчитывается маршрут")
    def test_switching_between_optimal_and_fast_changes_active_tab_and_route_data(self, route_page):
        route_page.click_mode_by_text(RouteModes.OPTIMAL)
        optimal_route_data = (
            route_page.get_route_price_text(),
            route_page.get_route_duration_text(),
        )

        route_page.click_mode_by_text(RouteModes.FAST)
        fast_route_data = (
            route_page.get_route_price_text(),
            route_page.get_route_duration_text(),
        )
        active_mode_text = route_page.get_active_mode_text()

        assert active_mode_text == RouteModes.FAST
        assert optimal_route_data != fast_route_data

    @allure.title("При выборе Быстрый активна кнопка Вызвать такси")
    def test_fast_mode_has_call_taxi_button(self, fast_route_page):
        is_call_taxi_button_visible = fast_route_page.is_call_taxi_button_visible()
        call_taxi_button_text = fast_route_page.get_call_taxi_button_text()

        assert is_call_taxi_button_visible is True
        assert call_taxi_button_text == ExpectedTexts.CALL_TAXI_BUTTON_TEXT

    @allure.title("При выборе режима Свой становятся доступны типы передвижения")
    def test_custom_mode_activates_transport_types(self, custom_route_page):
        disabled_types_count = custom_route_page.get_disabled_types_count()

        assert disabled_types_count == 0

    @allure.title("При выборе Свой и Драйв активна кнопка Забронировать")
    def test_custom_mode_drive_shows_booking_button(self, custom_route_page):
        custom_route_page.click_drive_transport()
        smart_button_text = custom_route_page.get_smart_button_text()

        assert smart_button_text == ExpectedTexts.BOOK_BUTTON_TEXT