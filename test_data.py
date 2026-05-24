class Config:
    BASE_URL = "https://qa-scooter.education-services.ru/"


FAQ_PARAMS = [
    (
        "Сколько это стоит? И как оплатить?",
        "Сутки — 400 рублей",
    ),
    (
        "Хочу сразу несколько самокатов! Так можно?",
        "один заказ — один самокат",
    ),
    (
        "Как рассчитывается время аренды?",
        "Отсчёт времени аренды начинается с момента",
    ),
    (
        "Можно ли заказать самокат прямо на сегодня?",
        "Только начиная с завтрашнего дня",
    ),
    (
        "Можно ли продлить заказ или вернуть самокат раньше?",
        "Пока что нет",
    ),
    (
        "Вы привозите зарядку вместе с самокатом?",
        "Самокат приезжает к вам с полной зарядкой",
    ),
    (
        "Можно ли отменить заказ?",
        "Да, пока самокат не привезли",
    ),
    (
        "Я жизу за МКАДом, привезёте?",
        "Да, обязательно",
    ),
]


class OrderData:
    def __init__(self, first_name, last_name, address, metro, phone, rental, color, comment=""):
        self.first_name = first_name
        self.last_name = last_name
        self.address = address
        self.metro = metro
        self.phone = phone
        self.rental = rental
        self.color = color
        self.comment = comment


ORDER_SCENARIOS = [
    (
        "top",
        OrderData(
            first_name="Анна",
            last_name="Петрова",
            address="ул. Садовая, 5",
            metro="Сокол",
            phone="+79001111111",
            rental="сутки",
            color="black",
            comment="Позвоните заранее",
        ),
    ),
    (
        "bottom",
        OrderData(
            first_name="Сергей",
            last_name="Иванов",
            address="пр. Мира, 10",
            metro="Черкизовская",
            phone="+79002222222",
            rental="двое суток",
            color="grey",
            comment="",
        ),
    ),
]
