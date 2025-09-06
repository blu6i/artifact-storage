def is_valid_name(value: str) -> bool:
    """
    Валидатор для названия артефакта
    Args:
        value (str): Название артефакта
    Returns:
        bool: Результат валидации
    """
    return isinstance(value, str) and len(value) >= 3

def is_valid_weight(value: float | int) -> bool:
    """
    Валидатор для веса артефакта
    Args:
        value (float, int): вес артефакта
    Returns:
        bool: результат валидации
    """
    return isinstance(value, (float, int)) and float(value) > 0

def is_valid_rarity(value: str) -> bool:
    """
    Валидатор для редкости артефакта
    Args:
        value (str): название редкости
    Returns:
        bool: результат валидации
    """
    RARITY_LIST = ["common", "rare", "epic", "legendary"]
    return value in RARITY_LIST

class ValidatedAttribute:
    """
    Валидатор передаваемых атрибутов

    Attributes:
        valid_func: функция для проверки валидации данных

    Methods:
        __init__(self, valid_func): Инициализация дескриптора
        __get__(self, instance, owner): Получить текущее значение атрибута
        __set__(self, instance, value): Установить новое значение атрибуту
        __set_name__(self, owner, name): Установить имя для дескриптора
    """
    def __init__(self, valid_func):
        self._valid_func = valid_func
    def __set_name__(self, owner, name):
        self.name = "_" + name
    def __set__(self, instance, value):
        if self._valid_func(value):
            instance.__dict__[self.name] = value
        else:
            raise ValueError("Неверный формат")
    def __get__(self, instance, owner):
        return instance.__dict__.get(self.name, None)

class ArtifactItem:
    """
    Класс для артефактов

    Attributes:
        name: название артефактов
        weight: вес артефакта
        rarity: редкость артефакта

    Methods:
        __init__(self, valid_func): Инициализация дескриптора
        __get__(self, instance, owner): Получить текущее значение атрибута
        __set__(self, instance, value): Установить новое значение атрибуту
        __set_name__(self, owner, name): Установить имя для дескриптора
    """
    name = ValidatedAttribute(is_valid_name)
    weight = ValidatedAttribute(is_valid_weight)
    rarity = ValidatedAttribute(is_valid_rarity)
    def __init__(self, name: str, weight: float, rarity: str):
        self.name = name
        self.weight = weight
        self.rarity = rarity
    def __str__(self):
        return (f"Артефакт: {self.name}\n"
                f"Вес: {self.weight}\n"
                f"Редкость: {self.rarity}\n")
    def is_legendary(self):
        return self.rarity == "legendary"


# =====[Рюкзачок]=====
class Storage:
    def __init__(self, max_weight: int | float):
        self._max_weight = max_weight
        self._items: list[ArtifactItem] = []
    def add_item(self, item: ArtifactItem):
        if self.get_total_weight() + item.weight <= self._max_weight:
            self._items.append(item)
        else:
            raise ValueError("Превышен максимальный вес рюкзачка")
    def remove_item(self, index: int):
        del self._items[index]
    def get_total_weight(self):
        return sum([item.weight for item in self._items])
    @property
    def items(self):
        return self._items.copy()



if __name__ == "__main__":
    a1 = ArtifactItem("Обручь", 300, "legendary")

    a1.rarity = "common"
    print(a1.rarity)
    print(a1)

