from selenium.webdriver.common.by import By


class MainPageLocators:
    FROM_INPUT = (By.ID, "from")
    TO_INPUT = (By.ID, "to")

    ROUTE_MARKERS = (By.CSS_SELECTOR, "[class*='image-with-content']")
    RESULTS_CONTAINER = (By.CSS_SELECTOR, ".results-container")
    RESULTS_PRICE_TEXT = (By.CSS_SELECTOR, ".results-text .text")
    RESULTS_DURATION_TEXT = (By.CSS_SELECTOR, ".results-text .duration")
    RESULTS_ACTION_BUTTON = (By.CSS_SELECTOR, ".results-text .button.round")

    MODES = (By.CSS_SELECTOR, ".modes-container .mode")
    ACTIVE_MODE = (By.CSS_SELECTOR, ".modes-container .mode.active")

    TYPES = (By.CSS_SELECTOR, ".types-container .type")
    ACTIVE_TYPE = (By.CSS_SELECTOR, ".types-container .type.active")
    DISABLED_TYPES = (By.CSS_SELECTOR, ".types-container .type.disabled")