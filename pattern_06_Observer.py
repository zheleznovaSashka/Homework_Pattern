from __future__ import annotations
from abc import ABC, abstractmethod
from random import randrange
from typing import List


class Subject(ABC):
    """
    Интерфейс издателя объявляет набор методов для управлениями подписчиками.
    """

    @abstractmethod
    def get_state(self):
        pass

    @abstractmethod
    def attach(self, observer: Observer):
        """
        Присоединяет наблюдателя к издателю.
        """
        pass

    @abstractmethod
    def detach(self, observer: Observer):
        """
        Отсоединяет наблюдателя от издателю.
        """
        pass

    @abstractmethod
    def notify(self):
        """
        Уведомляет всех наблюдателей о событии.
        """
        pass


class ConcreteSubject(Subject):
    """
    Издатель владеет некоторым важным состоянием и оповещает наблюдателей о его
    изменениях.
    """
    _state: int = None
    """
    Для удобства в этой переменной хранится состояние Издателя, необходимое всем
    подписчикам.
    """
    _observers: List[Observer] = []
    """
    Список подписчиков. В реальной жизни список подписчиков может храниться в
    более подробном виде (классифицируется по типу события и т.д.)
    """

    def get_state(self):
        return self._state

    def attach(self, observer: Observer):
        print(f'Subject: добавлен наблюдатель')
        self._observers.append(observer)

    def detach(self, observer: Observer):
        if observer in self._observers:
            self._observers.remove(observer)
        else:
            print(f'Subject: наблюдателя нет в списке')

    """
    Методы управления подпиской.
    """

    def notify(self):
        """
        Запуск обновления в каждом подписчике.
        """
        print(f'Subject: Уведомляю наблюдателей...')
        for observer in self._observers:
            observer.update(self)

    def some_business_logic(self):
        """
        Обычно логика подписки – только часть того, что делает Издатель.
        Издатели часто содержат некоторую важную бизнес-логику, которая
        запускает метод уведомления всякий раз, когда должно произойти что-то
        важное (или после этого).
        """
        print("\nSubject: Я делаю что важное.")
        self._state = randrange(0, 10)

        print(f"\nSubject: Мое состояние изменилось на: {self._state}")
        self.notify()


class Observer(ABC):
    """
    Интерфейс Наблюдателя объявляет метод уведомления, который издатели
    используют для оповещения своих подписчиков.
    """

    @abstractmethod
    def update(self, subject: Subject):
        """
        Получить обновление от субъекта.
        """
        pass


"""
Конкретные Наблюдатели реагируют на обновления, выпущенные Издателем, к которому
они прикреплены.
"""


class ConcreteObserverA(Observer):
    def update(self, subject: Subject):
        if subject.get_state() < 3:
            print("ConcreteObserverA: реагирую на событие")


class ConcreteObserverB(Observer):
    def update(self, subject: Subject):
        if subject.get_state() == 0 or subject.get_state() >= 3:
            print("ConcreteObserverB: реагирую на событие")


if __name__ == "__main__":
    # Клиентский код.

    subject = ConcreteSubject()

    observer_a = ConcreteObserverA()
    subject.attach(observer_a)

    observer_b = ConcreteObserverB()
    subject.attach(observer_b)

    subject.some_business_logic()
    subject.some_business_logic()

    subject.detach(observer_a)

    subject.some_business_logic()
