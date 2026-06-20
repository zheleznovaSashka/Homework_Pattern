from __future__ import annotations
from abc import ABC, abstractmethod
from datetime import datetime
from random import sample
from string import ascii_letters


class Originator:
    """
    Создатель содержит некоторое важное состояние, которое может со временем
    меняться. Он также объявляет метод сохранения состояния внутри снимка и
    метод восстановления состояния из него.
    """

    _state = None
    """
    Для удобства состояние создателя хранится внутри одной переменной.
    """

    def __init__(self, state: str):
        self._state = state
        print(f'Originator: Мое базовое состояние: {self._state}')

    def do_something(self):
        """
        Бизнес-логика Создателя может повлиять на его внутреннее состояние.
        Поэтому клиент должен выполнить резервное копирование состояния с
        помощью метода save перед запуском методов бизнес-логики.
        """
        print(f'Originator: я делаю что-то важное.')
        self._state = Originator._generate_random_string(30)
        print(f'Originator: и мое изменилось на: {self._state}')

    @staticmethod
    def _generate_random_string(length: int = 10):
        return ''.join(sample(ascii_letters, length))

    def save(self):
        return ConcreteMemento(self._state)

    def restore(self, memento: Memento):
        """
        Восстанавливает состояние Создателя из объекта снимка.
        """
        self._state = memento.get_state()
        print(f'Originator: Мое состояние изменилось на {self._state}')


class Memento(ABC):
    """
    Интерфейс Снимка предоставляет способ извлечения метаданных снимка, таких
    как дата создания или название. Однако он не раскрывает состояние Создателя.
    """

    @abstractmethod
    def get_name(self):
        pass

    @abstractmethod
    def get_date(self):
        pass

    @abstractmethod
    def get_state(self):
        pass


class ConcreteMemento(Memento):
    def __init__(self, state: str):
        self._state = state
        self._date = str(datetime.now())[:19]

    def get_state(self):
        """
        Создатель использует этот метод, когда восстанавливает своё состояние.
        """
        return self._state

    def get_name(self):
        """
        Остальные методы используются Опекуном для отображения метаданных.
        """
        return f'{self._date} / ({self._state[0:9]}...)'

    def get_date(self):
        return self._date


class Caretaker:
    """
    Опекун не зависит от класса Конкретного Снимка. Таким образом, он не имеет
    доступа к состоянию создателя, хранящемуся внутри снимка. Он работает со
    всеми снимками через базовый интерфейс Снимка.
    """

    def __init__(self, originator: Originator):
        self._mementos = []
        self._originator = originator

    def backup(self):
        print("\nCaretaker: Сохраняю состояние Originator...")
        self._mementos.append(self._originator.save())

    def undo(self):
        if not len(self._mementos):
            return

        memento = self._mementos.pop()
        print(f'Caretaker: Возвращаем состояние к {memento.get_name()}')
        try:
            self._originator.restore(memento)
        except Exception:
            self.undo()

    def show_history(self):
        print("Caretaker: отображаю список состояний (снимков)")
        for memento in self._mementos:
            print(memento.get_name())


if __name__ == "__main__":
    originator = Originator("Super-duper-super-puper-super.")
    caretaker = Caretaker(originator)
    caretaker.backup()

    originator.do_something()
    caretaker.backup()

    originator.do_something()
    caretaker.backup()

    originator.do_something()
    caretaker.backup()

    print()
    caretaker.show_history()

    print("\nClient: Now, let's rollback!\n")
    caretaker.undo()
    caretaker.show_history()

    print("\nClient: Once more!\n")
    caretaker.undo()
    caretaker.show_history()
