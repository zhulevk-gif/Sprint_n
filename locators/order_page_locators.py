from selenium.webdriver.common.by import By


class OrderPageLocators:
    TARIFF_PICKER = (By.CSS_SELECTOR, ".tariff-picker.shown")
    TARIFF_CARDS = (By.CSS_SELECTOR, ".tariff-cards .tcard")
    ACTIVE_TARIFF_CARD = (By.CSS_SELECTOR, ".tariff-cards .tcard.active")
    TARIFF_CARD_TITLE = (By.CSS_SELECTOR, ".tcard-title")
    TARIFF_CARD_PRICE = (By.CSS_SELECTOR, ".tcard-price")
    TARIFF_CARD_INFO_BUTTON = (By.CSS_SELECTOR, ".i-button")

    TOOLTIP_VISIBLE = (By.CSS_SELECTOR, ".__react_component_tooltip.show, .i-floating-tooltip")
    TOOLTIP_TITLE = (By.CSS_SELECTOR, ".i-title")
    TOOLTIP_PREFIX = (By.CSS_SELECTOR, ".i-dPrefix")
    TOOLTIP_POSTFIX = (By.CSS_SELECTOR, ".i-dPostfix")

    PHONE_BUTTON = (By.CSS_SELECTOR, ".np-button")
    PHONE_MODAL_TITLE = (By.CSS_SELECTOR, ".number-picker.open .head")
    PHONE_INPUT = (By.ID, "phone")
    PHONE_NEXT_BUTTON = (By.CSS_SELECTOR, ".number-picker.open .buttons button")
    PHONE_ERROR_TEXT = (By.CSS_SELECTOR, ".number-picker.open .error")
    PHONE_MODAL_CLOSE_BUTTON = (By.CSS_SELECTOR, ".number-picker.open .section-close")

    PAYMENT_BUTTON = (By.CSS_SELECTOR, ".pp-button")
    PAYMENT_MODAL_TITLE = (By.CSS_SELECTOR, ".payment-picker.open .head")
    CASH_ROW = (By.CSS_SELECTOR, ".payment-picker.open .pp-row")
    CASH_CHECKBOX = (By.ID, "cash")
    ADD_CARD_ROW = (By.CSS_SELECTOR, ".payment-picker.open .pp-row.disabled")
    PAYMENT_MODAL_CLOSE_BUTTON = (By.CSS_SELECTOR, ".payment-picker.open .section-close")

    COMMENT_INPUT = (By.ID, "comment")

    REQS_SECTION = (By.CSS_SELECTOR, ".reqs")
    REQS_HEADER = (By.CSS_SELECTOR, ".reqs-header")
    LAPTOP_SWITCH = (By.CSS_SELECTOR, ".switch-input")
    REQUIREMENT_ITEMS = (By.CSS_SELECTOR, ".reqs .r")

    ORDER_BUTTON = (By.CSS_SELECTOR, ".smart-button")

    ORDER_MODAL = (By.CSS_SELECTOR, ".order.shown")
    ORDER_HEADER = (By.CSS_SELECTOR, ".order.shown .order-header")
    ORDER_SUBBODY = (By.CSS_SELECTOR, ".order.shown .order-subbody")
    ORDER_CANCEL_BUTTON = (
        By.XPATH,
        "//div[contains(@class,'order') and contains(@class,'shown')]//*[normalize-space()='Отменить']"
    )
    ORDER_DETAILS_BUTTON = (
        By.XPATH,
        "//div[contains(@class,'order') and contains(@class,'shown')]//*[normalize-space()='Детали']"
    )