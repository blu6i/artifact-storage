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

def is_valid_count(value: int) -> bool:
    """
    Валидация на ввод корректного количества чего-либо
    Args:
        value (int): вводимое количество
    Returns:
        bool: Результат валидации
    """
    return isinstance(value, int) and value > 0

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
        return (f"Артефакт: {self.name} "
                f"Вес: {self.weight} "
                f"Редкость: {self.rarity} ")
    def is_legendary(self):
        return self.rarity == "legendary"


# =====[Рюкзачок]=====
class Storage:
    """
    Класс для сундуков
    Attributes:
        _max_weight (str): максимальный размер хранилища
        _items (arr): список объектов внутри
    Methods:
        __init__: инициализация объекта
        __str__: строчный вывод
        add_item: добавление объекта в хранилище
        remove_item: удаление объекта по индексу из хранилища
        get_total_weight: расчет сколько занято место в хранилище
        items: список объектов в хранилище
        get_items_by_rarity: список объектов по редкости
        _sort_storage: сортировка списка по ключу
        get_heaviest: список тяжелых Н вещей
        find_by_name: поиск объекта по имени
        remove_by_name: удаление объекта по имени
        __len__: количество объектов в списке
        __iter__: итератор списка
        __contains__: проверка на наличие объекта в списке по имени и по объекту
    """
    def __init__(self, max_weight: int | float):
        self._max_weight = max_weight
        self._items: list[ArtifactItem] = []
    def __str__(self):
        text = ""
        for item in self._items:
            text += f"{item.name} {item.weight} {item.rarity}\n"
        return text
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
    def get_items_by_rarity(self, rarity):
        if is_valid_rarity(rarity):
            return [item for item in self._items if item.rarity == rarity]
        else:
            raise ValueError("Неверно задана редкость для поиска")
    def _sort_storage(self, key, reverse=False):
        return sorted(self._items, key=lambda a: getattr(a, key), reverse=reverse)
    def get_heaviest(self, n):
        if is_valid_count(n):
            result = self._sort_storage("weight", reverse=True)[:n]
            return result
        else:
            raise ValueError("Неверно задан диапазон")
    def find_by_name(self, name: str):
        for item in self._items:
            if item.name == name:
                return item
        return None
    def remove_by_name(self, name: str):
        flag = False
        for idx, item in enumerate(self._items):
            if item.name == name:
                del self._items[idx]
                flag = True
                break
        if not flag:
            raise ValueError("Неверно задано имя артефакта")
    def __len__(self):
        return len(self._items)
    def __iter__(self):
        return iter(self._items)
    def __contains__(self, item):
        if isinstance(item, ArtifactItem):
            return item in self._items
        else:
            return any(a.name == item for a in self._items)


if __name__ == "__main__":
    a1 = ArtifactItem("Обручь", 300, "legendary")
    a2 = ArtifactItem("Мешок", 100, "common")
    a3 = ArtifactItem("Туалет", 150, "rare")
    a4 = ArtifactItem("Горшок", 400, "epic")
    backpack = Storage(1000)
    backpack.add_item(a1)
    backpack.add_item(a2)
    backpack.add_item(a3)
    backpack.add_item(a4)
    print(backpack)
    print("----")
    #backpack.remove_by_name("мишка")
    print(backpack)
    if "Обручь" in backpack: print("+++")

