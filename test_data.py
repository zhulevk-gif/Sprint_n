class Urls:
    MAIN_PAGE_URL = "https://qa-routes.education-services.ru/"


class Addresses:
    FROM_ADDRESS = "Хамовнический вал, 34"
    TO_ADDRESS = "Зубовский бульвар, 37"
    SAME_ADDRESS = "Хамовнический вал, 34"


class RouteModes:
    OPTIMAL = "Оптимальный"
    FAST = "Быстрый"
    CUSTOM = "Свой"


class TransportIndexes:
    CAR = 0
    WALK = 1
    TAXI = 2
    BIKE = 3
    SCOOTER = 4
    DRIVE = 5


class ExpectedTexts:
    SAME_ROUTE_PRICE_TEXT = "Бесплатно"
    SAME_ROUTE_DURATION_TEXT = "В пути 0 мин."
    CALL_TAXI_BUTTON_TEXT = "Вызвать такси"
    BOOK_BUTTON_TEXT = "Забронировать"
    PHONE_MODAL_TITLE = "Введите номер телефона"
    PAYMENT_MODAL_TITLE = "Способ оплаты"
    ORDER_DETAILS_TITLE = "Еще про поездку"


class TaxiOrderData:
    PHONE = "+79998887766"
    COMMENT = "Позвоните за минуту"
    PAYMENT_METHOD = "Наличные"


class TaxiTariffs:
    WORK = "Рабочий"
    SLEEPY = "Сонный"
    VACATION = "Отпускной"
    TALKATIVE = "Разговорчивый"
    COMFORTING = "Утешительный"
    GLAMOROUS = "Глянцевый"

    ALL = [
        WORK,
        SLEEPY,
        VACATION,
        TALKATIVE,
        COMFORTING,
        GLAMOROUS,
    ]


class TaxiTooltipTexts:
    DATA = {
        "Рабочий": {
            "prefix": "Для деловых особ, которых отвлекают",
            "postfix": "— В салоне нет доступа к асоциальным сетям — Выдвижной столик для ноутбука",
        },
        "Сонный": {
            "prefix": "Если мысли не выходят из головы",
            "postfix": "— Вас сопровождает спутник с тремя высшими образованиями — Можете обсудить любую тему — от трендов в Тик-токе до квантовой механики",
        },
        "Отпускной": {
            "prefix": "Если пришла пора отдохнуть",
            "postfix": "— В салоне массажное кресло — В бардачке — расслабляющие маски для лица и патчи.",
        },
        "Разговорчивый": {
            "prefix": "Для тех, кто не выспался",
            "postfix": "— В салоне кресло-кровать — На сиденье мягкая игрушка — по желанию — Водитель ведёт плавно, чтобы вы дремали сладко",
        },
        "Утешительный": {
            "prefix": "Если хочется свернуться калачиком",
            "postfix": "— В салоне мягкий плед и носовые платки — Водитель за звуконепроницаемой шторкой — Персональное ведёрко с мороженым",
        },
        "Глянцевый": {
            "prefix": "Если нужно блистать",
            "postfix": "— В салоне неоновая подсветка — С потолка автомобиля непрерывно летят блёстки — Салон прошёл верификацию на инстаграммность у лучших экспертов",
        },
    }