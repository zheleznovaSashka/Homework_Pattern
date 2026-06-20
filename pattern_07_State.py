from __future__ import annotations
from abc import ABC, abstractmethod


class Context:
    """
    Контекст определяет интерфейс, представляющий интерес для клиентов. Он также
    хранит ссылку на экземпляр подкласса Состояния, который отображает текущее
    состояние Контекста.
    """
    _state = None
    """
    Ссылка на текущее состояние Контекста.
    """

    def __init__(self, state: State):
        self.transition_to(state)

    def transition_to(self, state: State):
        """
        Контекст позволяет изменять объект Состояния во время выполнения.
        """
        print(f'Context: Переходим к {type(state).__name__}')  # Context: Transition to {type(state).__name__}
        self._state = state
        self._state.context = self

    """
    Контекст делегирует часть своего поведения текущему объекту Состояния.
    """

    def request1(self):
        self._state.handle1()

    def request2(self):
        self._state.handle2()


class State(ABC):
    """
    Базовый класс Состояния объявляет методы, которые должны реализовать все
    Конкретные Состояния, а также предоставляет обратную ссылку на объект
    Контекст, связанный с Состоянием. Эта обратная ссылка может использоваться
    Состояниями для передачи Контекста другому Состоянию.
    """

    @property
    def context(self) -> Context:
        return self._context

    @context.setter
    def context(self, context: Context):
        self._context = context

    @abstractmethod
    def handle1(self):
        pass

    @abstractmethod
    def handle2(self):
        pass


"""
Конкретные Состояния реализуют различные модели поведения, связанные с
состоянием Контекста.
"""


class ConcreteStateA(State):
    def handle1(self):
        print("ConcreteStateA: выполняем запрос1")
        print("ConcreteStateA: хотим изменить состояние контекста на ConcreteStateB")
        self.context.transition_to(ConcreteStateB())

    def handle2(self):
        print("ConcreteStateA: выполняем запрос2")


class ConcreteStateB(State):
    def handle1(self):
        print("ConcreteStateB: выполняем запрос1")

    def handle2(self):
        print("ConcreteStateA: выполняем запрос2")
        print("ConcreteStateB: хотим изменить состояние контекста на ConcreteStateA")
        self.context.transition_to(ConcreteStateA())


if __name__ == "__main__":
    # Клиентский код.

    context = Context(ConcreteStateA())
    context.request1()
    context.request2()
