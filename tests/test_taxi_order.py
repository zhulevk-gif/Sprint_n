import allure
import pytest

from test_data import (
    Addresses,
    ExpectedTexts,
    TaxiOrderData,
    TaxiTariffs,
    TaxiTooltipTexts,
)


@allure.epic("Яндекс.Маршруты")
@allure.feature("Заказ тарифа Такси")
class TestTaxiOrder:
    @allure.title("Форма заказа такси содержит 6 тарифов и один активный тариф")
    def test_taxi_order_form_contains_six_tariffs_and_one_active(self, opened_order_page):
        tariff_cards_count = opened_order_page.get_tariff_cards_count()
        is_active_tariff_visible = opened_order_page.is_active_tariff_visible()

        assert tariff_cards_count == 6
        assert is_active_tariff_visible is True

    @allure.title("Под тарифами отображаются поля телефона, оплаты, комментария и требований")
    def test_taxi_order_form_contains_required_fields(self, opened_order_page):
        is_phone_button_visible = opened_order_page.is_phone_button_visible()
        is_payment_button_visible = opened_order_page.is_payment_button_visible()
        is_comment_input_visible = opened_order_page.is_comment_input_visible()
        is_requirements_section_visible = opened_order_page.is_requirements_section_visible()

        assert is_phone_button_visible is True
        assert is_payment_button_visible is True
        assert is_comment_input_visible is True
        assert is_requirements_section_visible is True

    @allure.title("Модалка телефона открывается из формы заказа")
    def test_phone_modal_opens_from_order_form(self, opened_order_page):
        opened_order_page.click_phone_button()
        phone_modal_title = opened_order_page.get_phone_modal_title()

        assert phone_modal_title == ExpectedTexts.PHONE_MODAL_TITLE

    @allure.title("Модалка оплаты содержит наличные и строку добавления карты")
    def test_payment_modal_contains_cash_and_add_card(self, opened_order_page):
        opened_order_page.click_payment_button()
        payment_modal_title = opened_order_page.get_payment_modal_title()
        is_cash_row_visible = opened_order_page.is_cash_row_visible()
        is_cash_checkbox_selected = opened_order_page.is_cash_checkbox_selected()
        is_add_card_row_visible = opened_order_page.is_add_card_row_visible()

        assert payment_modal_title == ExpectedTexts.PAYMENT_MODAL_TITLE
        assert is_cash_row_visible is True
        assert is_cash_checkbox_selected is True
        assert is_add_card_row_visible is True

    @pytest.mark.parametrize(
        "tariff_name, expected_prefix, expected_postfix",
        [
            pytest.param(
                TaxiTariffs.WORK,
                TaxiTooltipTexts.DATA["Рабочий"]["prefix"],
                TaxiTooltipTexts.DATA["Рабочий"]["postfix"],
                id="work",
            ),
            pytest.param(
                TaxiTariffs.SLEEPY,
                TaxiTooltipTexts.DATA["Сонный"]["prefix"],
                TaxiTooltipTexts.DATA["Сонный"]["postfix"],
                marks=pytest.mark.xfail(reason="Баг в описании тарифа Сонный"),
                id="sleepy",
            ),
            pytest.param(
                TaxiTariffs.VACATION,
                TaxiTooltipTexts.DATA["Отпускной"]["prefix"],
                TaxiTooltipTexts.DATA["Отпускной"]["postfix"],
                id="vacation",
            ),
            pytest.param(
                TaxiTariffs.TALKATIVE,
                TaxiTooltipTexts.DATA["Разговорчивый"]["prefix"],
                TaxiTooltipTexts.DATA["Разговорчивый"]["postfix"],
                marks=pytest.mark.xfail(reason="Баг в описании тарифа Разговорчивый"),
                id="talkative",
            ),
            pytest.param(
                TaxiTariffs.COMFORTING,
                TaxiTooltipTexts.DATA["Утешительный"]["prefix"],
                TaxiTooltipTexts.DATA["Утешительный"]["postfix"],
                id="comforting",
            ),
            pytest.param(
                TaxiTariffs.GLAMOROUS,
                TaxiTooltipTexts.DATA["Глянцевый"]["prefix"],
                TaxiTooltipTexts.DATA["Глянцевый"]["postfix"],
                id="glamorous",
            ),
        ],
    )
    @allure.title("При наведении на иконку тарифа отображается корректное описание")
    def test_tariff_tooltip_matches_spec(
        self,
        opened_order_page,
        tariff_name,
        expected_prefix,
        expected_postfix,
    ):
        tooltip_data = opened_order_page.get_tooltip_data_by_tariff_name(tariff_name)

        assert tooltip_data["title"] == tariff_name
        assert tooltip_data["prefix"] == expected_prefix
        assert tooltip_data["postfix"] == expected_postfix

    @pytest.mark.xfail(reason="На стенде нестабилен полный поток оформления заказа такси")
    @allure.title("Полный поток заказа такси")
    def test_full_taxi_order_flow(self, opened_order_page):
        opened_order_page.click_tariff_by_name(TaxiTariffs.WORK)
        selected_tariff_price = opened_order_page.get_tariff_price_by_name(TaxiTariffs.WORK)

        opened_order_page.click_phone_button()
        opened_order_page.set_phone_number(TaxiOrderData.PHONE)
        opened_order_page.click_phone_next_button()

        opened_order_page.set_comment(TaxiOrderData.COMMENT)
        opened_order_page.click_laptop_switch()
        opened_order_page.click_order_button()

        is_order_modal_visible = opened_order_page.is_order_modal_visible()
        order_header_text = opened_order_page.get_order_header_text()
        order_subbody_text = opened_order_page.get_order_subbody_text()

        assert is_order_modal_visible is True
        assert "приедет" in order_header_text
        assert Addresses.FROM_ADDRESS in order_subbody_text
        assert Addresses.TO_ADDRESS in order_subbody_text
        assert TaxiOrderData.PAYMENT_METHOD in order_subbody_text
        assert selected_tariff_price in order_subbody_text