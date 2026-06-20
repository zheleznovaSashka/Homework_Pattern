from __future__ import annotations
from abc import ABC


class Mediator(ABC):
    """
    Интерфейс Посредника предоставляет метод, используемый компонентами для
    уведомления посредника о различных событиях. Посредник может реагировать на
    эти события и передавать исполнение другим компонентам.
    """

    def notify(self, sender: object, event: str):
        pass


class ConcreteMediator(Mediator):
    def __init__(self, component1: Component1, component2: Component2):
        self._component1 = component1
        self._component1.mediator = self
        self._component2 = component2
        self._component2.mediator = self

    def notify(self, sender: object, event: str):
        if event == 'A':
            print('ConcreteMediator: реагирую на событие А и инициирую необходимые действия.')
            self._component2.do_c()
        elif event == 'D':
            print('ConcreteMediator: реагирую на событие D и инициирую необходимые действия.')
            self._component1.do_b()
            self._component2.do_c()


class BaseComponent:
    """
    Базовый Компонент обеспечивает базовую функциональность хранения экземпляра
    посредника внутри объектов компонентов.
    """

    def __init__(self, mediator: Mediator = None):
        self._mediator = mediator

    @property
    def mediator(self):
        return self._mediator

    @mediator.setter
    def mediator(self, mediator):
        if isinstance(mediator, Mediator):
            self._mediator = mediator
        else:
            print(f'Ошибка передан объект неподходящего класса.')


"""
Конкретные Компоненты реализуют различную функциональность. Они не зависят от
других компонентов. Они также не зависят от каких-либо конкретных классов
посредников.
"""


class Component1(BaseComponent):
    def do_a(self):
        print(f'Component1 does A')
        self.mediator.notify(self, "A")

    def do_b(self):
        print(f'Component1 does B.')
        self.mediator.notify(self, 'B')


class Component2(BaseComponent):
    def do_c(self):
        print(f'Component2 does C.')
        self.mediator.notify(self, "C")

    def do_d(self):
        print(f'Component2 does D.')
        self.mediator.notify(self, 'D')


if __name__ == "__main__":
    # Клиентский код.
    c1 = Component1()
    c2 = Component2()
    mediator = ConcreteMediator(c1, c2)

    print("Client triggers operation A.")
    c1.do_a()

    print("\n", end="")

    print("Client triggers operation D.")
    c2.do_d()
