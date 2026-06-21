from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from test_data import TransportIndexes


class MainPage(BasePage):
    def fill_addresses(self, from_address, to_address):
        self.set_text(MainPageLocators.FROM_INPUT, from_address)
        self.set_text(MainPageLocators.TO_INPUT, to_address)

    def get_route_markers_count(self):
        return len(self.find_elements(MainPageLocators.ROUTE_MARKERS))

    def is_results_container_visible(self):
        return self.is_element_visible(MainPageLocators.RESULTS_CONTAINER)

    def get_route_price_text(self):
        return self.get_text(MainPageLocators.RESULTS_PRICE_TEXT)

    def get_route_duration_text(self):
        return self.get_text(MainPageLocators.RESULTS_DURATION_TEXT)

    def click_mode_by_text(self, mode_text):
        modes = self.find_elements(MainPageLocators.MODES)
        for mode in modes:
            if mode.text == mode_text:
                mode.click()
                return

    def get_active_mode_text(self):
        return self.get_text(MainPageLocators.ACTIVE_MODE)

    def get_disabled_types_count(self):
        return len(self.driver.find_elements(*MainPageLocators.DISABLED_TYPES))

    def click_transport_by_index(self, index):
        transport_types = self.find_elements(MainPageLocators.TYPES)
        transport_types[index].click()

    def click_taxi_transport(self):
        self.click_transport_by_index(TransportIndexes.TAXI)

    def click_drive_transport(self):
        self.click_transport_by_index(TransportIndexes.DRIVE)

    def is_call_taxi_button_visible(self):
        return self.is_element_visible(MainPageLocators.RESULTS_ACTION_BUTTON)

    def get_call_taxi_button_text(self):
        return self.get_text(MainPageLocators.RESULTS_ACTION_BUTTON)

    def click_call_taxi_button(self):
        self.click_element(MainPageLocators.RESULTS_ACTION_BUTTON)

    def is_smart_button_visible(self):
        return self.is_element_visible(MainPageLocators.RESULTS_ACTION_BUTTON)

    def get_smart_button_text(self):
        return self.get_text(MainPageLocators.RESULTS_ACTION_BUTTON)