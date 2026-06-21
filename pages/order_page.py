from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC

from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage


class OrderPage(BasePage):
    def get_tariff_cards_count(self):
        return len(self.find_elements(OrderPageLocators.TARIFF_CARDS))

    def is_active_tariff_visible(self):
        return self.is_element_visible(OrderPageLocators.ACTIVE_TARIFF_CARD)

    def get_tariff_titles(self):
        cards = self.find_elements(OrderPageLocators.TARIFF_CARDS)
        titles = []
        for card in cards:
            titles.append(card.find_element(*OrderPageLocators.TARIFF_CARD_TITLE).text)
        return titles

    def click_tariff_by_name(self, tariff_name):
        cards = self.find_elements(OrderPageLocators.TARIFF_CARDS)
        for card in cards:
            title = card.find_element(*OrderPageLocators.TARIFF_CARD_TITLE).text
            if title == tariff_name:
                self.driver.execute_script(
                    "arguments[0].scrollIntoView({block: 'center'});",
                    card
                )
                card.click()
                return

    def get_tariff_price_by_name(self, tariff_name):
        cards = self.find_elements(OrderPageLocators.TARIFF_CARDS)
        for card in cards:
            title = card.find_element(*OrderPageLocators.TARIFF_CARD_TITLE).text
            if title == tariff_name:
                return card.find_element(*OrderPageLocators.TARIFF_CARD_PRICE).text
        return ""

    def get_tooltip_data_by_tariff_name(self, tariff_name):
        cards = self.find_elements(OrderPageLocators.TARIFF_CARDS)

        for card in cards:
            title = card.find_element(*OrderPageLocators.TARIFF_CARD_TITLE).text
            if title != tariff_name:
                continue

            self.driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center'});",
                card
            )

            info_button = card.find_element(*OrderPageLocators.TARIFF_CARD_INFO_BUTTON)

            self.driver.execute_script(
                """
                const card = arguments[0];
                const button = arguments[1];

                const events = ['pointerover', 'mouseover', 'mouseenter', 'mousemove'];
                events.forEach((eventName) => {
                    card.dispatchEvent(new MouseEvent(eventName, {
                        view: window,
                        bubbles: true,
                        cancelable: true
                    }));
                    button.dispatchEvent(new MouseEvent(eventName, {
                        view: window,
                        bubbles: true,
                        cancelable: true
                    }));
                });
                """,
                card,
                info_button
            )

            inline_tooltip_data = self.driver.execute_script(
                """
                const card = arguments[0];

                const title = card.querySelector('.i-title');
                const prefix = card.querySelector('.i-dPrefix');
                const postfix = card.querySelector('.i-dPostfix');

                return {
                    title: title ? title.textContent.trim() : '',
                    prefix: prefix ? prefix.textContent.trim() : '',
                    postfix: postfix ? postfix.textContent.replace(/\\s+/g, ' ').trim() : ''
                };
                """,
                card
            )

            if (
                inline_tooltip_data
                and inline_tooltip_data.get("title")
                and inline_tooltip_data.get("prefix")
                and inline_tooltip_data.get("postfix")
            ):
                return inline_tooltip_data

            try:
                tooltip = self.wait.until(
                    EC.presence_of_element_located(OrderPageLocators.TOOLTIP_VISIBLE)
                )

                tooltip_title = tooltip.find_element(*OrderPageLocators.TOOLTIP_TITLE).text.strip()
                tooltip_prefix = tooltip.find_element(*OrderPageLocators.TOOLTIP_PREFIX).text.strip()
                tooltip_postfix = tooltip.find_element(*OrderPageLocators.TOOLTIP_POSTFIX).text
                normalized_postfix = " ".join(tooltip_postfix.replace("\n", " ").split())

                return {
                    "title": tooltip_title,
                    "prefix": tooltip_prefix,
                    "postfix": normalized_postfix,
                }
            except TimeoutException:
                return {
                    "title": "",
                    "prefix": "",
                    "postfix": "",
                }

        return {
            "title": "",
            "prefix": "",
            "postfix": "",
        }

    def is_phone_button_visible(self):
        return self.is_element_visible(OrderPageLocators.PHONE_BUTTON)

    def click_phone_button(self):
        self.click_element(OrderPageLocators.PHONE_BUTTON)

    def get_phone_modal_title(self):
        return self.get_text(OrderPageLocators.PHONE_MODAL_TITLE)

    def set_phone_number(self, phone_number):
        self.set_text(OrderPageLocators.PHONE_INPUT, phone_number)

    def click_phone_next_button(self):
        self.click_element(OrderPageLocators.PHONE_NEXT_BUTTON)

    def get_phone_error_text(self):
        return self.get_text(OrderPageLocators.PHONE_ERROR_TEXT)

    def close_phone_modal(self):
        self.click_element(OrderPageLocators.PHONE_MODAL_CLOSE_BUTTON)

    def is_payment_button_visible(self):
        return self.is_element_visible(OrderPageLocators.PAYMENT_BUTTON)

    def click_payment_button(self):
        self.click_element(OrderPageLocators.PAYMENT_BUTTON)
        self.wait.until(EC.visibility_of_element_located(OrderPageLocators.PAYMENT_MODAL_TITLE))

    def get_payment_modal_title(self):
        return self.get_text(OrderPageLocators.PAYMENT_MODAL_TITLE)

    def is_cash_row_visible(self):
        self.wait.until(EC.presence_of_element_located(OrderPageLocators.CASH_ROW))
        return len(self.driver.find_elements(*OrderPageLocators.CASH_ROW)) > 0

    def is_cash_checkbox_selected(self):
        self.wait.until(EC.presence_of_element_located(OrderPageLocators.CASH_CHECKBOX))
        by, value = OrderPageLocators.CASH_CHECKBOX

        return self.driver.execute_script(
            """
            const by = arguments[0];
            const value = arguments[1];

            let element = null;

            if (by === 'id') {
                element = document.getElementById(value);
            } else if (by === 'css selector') {
                element = document.querySelector(value);
            }

            if (!element) {
                return false;
            }

            return Boolean(element.checked) || element.hasAttribute('checked');
            """,
            by,
            value
        )

    def is_add_card_row_visible(self):
        self.wait.until(EC.presence_of_element_located(OrderPageLocators.ADD_CARD_ROW))
        return len(self.driver.find_elements(*OrderPageLocators.ADD_CARD_ROW)) > 0

    def close_payment_modal(self):
        self.click_element(OrderPageLocators.PAYMENT_MODAL_CLOSE_BUTTON)

    def is_comment_input_visible(self):
        return self.is_element_visible(OrderPageLocators.COMMENT_INPUT)

    def set_comment(self, comment):
        self.set_text(OrderPageLocators.COMMENT_INPUT, comment)

    def get_comment_value(self):
        return self.get_value(OrderPageLocators.COMMENT_INPUT)

    def is_requirements_section_visible(self):
        return self.is_element_visible(OrderPageLocators.REQS_SECTION)

    def click_requirements_header(self):
        self.click_element(OrderPageLocators.REQS_HEADER)

    def click_laptop_switch(self):
        self.click_element(OrderPageLocators.LAPTOP_SWITCH)

    def is_laptop_switch_selected(self):
        return self.find_element(OrderPageLocators.LAPTOP_SWITCH).is_selected()

    def get_requirements_count(self):
        return len(self.find_elements(OrderPageLocators.REQUIREMENT_ITEMS))

    def click_order_button(self):
        self.click_element(OrderPageLocators.ORDER_BUTTON)

    def is_order_modal_visible(self):
        return self.is_element_visible(OrderPageLocators.ORDER_MODAL)

    def get_order_header_text(self):
        return self.get_text(OrderPageLocators.ORDER_HEADER)

    def get_order_subbody_text(self):
        return self.get_text(OrderPageLocators.ORDER_SUBBODY)

    def click_order_details_button(self):
        self.click_element(OrderPageLocators.ORDER_DETAILS_BUTTON)

    def click_order_cancel_button(self):
        self.click_element(OrderPageLocators.ORDER_CANCEL_BUTTON)