import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from pages.main_page import MainPage
from pages.order_page import OrderPage
from test_data import Addresses, RouteModes, Urls


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    yield driver
    driver.quit()


@pytest.fixture
def main_page(driver):
    page = MainPage(driver)
    page.open(Urls.MAIN_PAGE_URL)
    return page


@pytest.fixture
def route_page(main_page):
    main_page.fill_addresses(Addresses.FROM_ADDRESS, Addresses.TO_ADDRESS)
    return main_page


@pytest.fixture
def same_address_page(main_page):
    main_page.fill_addresses(Addresses.SAME_ADDRESS, Addresses.SAME_ADDRESS)
    return main_page


@pytest.fixture
def fast_route_page(route_page):
    route_page.click_mode_by_text(RouteModes.FAST)
    return route_page


@pytest.fixture
def custom_route_page(route_page):
    route_page.click_mode_by_text(RouteModes.CUSTOM)
    return route_page


@pytest.fixture
def opened_order_page(fast_route_page):
    fast_route_page.click_call_taxi_button()
    return OrderPage(fast_route_page.driver)