from __future__ import annotations
from abc import ABC, abstractmethod


class Command(ABC):
    """
    Интерфейс Команды объявляет метод для выполнения команд.
    """

    @abstractmethod
    def execute(self):
        pass


class SimpleCommand(Command):
    """
    Некоторые команды способны выполнять простые операции самостоятельно.
    """

    def __init__(self, payload: str):
        self._payload = payload

    @property
    def payload(self):
        return self._payload

    def execute(self):
        print(f'SimpleCommand: Смотрите я могу делать простые вещи, например - печатать.',
              f'{self._payload}')


class ComplexCommand(Command):
    """
    Но есть и команды, которые делегируют более сложные операции другим
    объектам, называемым «получателями».
    """

    def __init__(self, receiver: Receiver, a: str, b: str):
        """
        Сложные команды могут принимать один или несколько объектов-получателей
        вместе с любыми данными о контексте через конструктор.
        """
        self._receiver = receiver
        self._a = a
        self._b = b

    def execute(self):
        """
         Команды могут делегировать выполнение любым методам получателя.
         """
        print(f'ComplexCommand: комплексная задача должна быть выполнена через объект-получатель', end='')
        self._receiver.do_something(self._a)
        self._receiver.do_something_else(self._b)


class Receiver:
    """
    Классы Получателей содержат некую важную бизнес-логику. Они умеют выполнять
    все виды операций, связанных с выполнением запроса. Фактически, любой класс
    может выступать Получателем.
    """

    def do_something(self, a: str):
        print(f'\nReceiver: работаем над ({a}.)', end='')

    def do_something_else(self, b: str):
        print(f'\nReceiver: также работаем над ({b}.)', end='')


class Invoker:
    """
    Отправитель связан с одной или несколькими командами. Он отправляет запрос
    команде.
    """
    _on_start = None
    _on_finish = None
    """
    Инициализация команд.
    """

    def set_on_start(self, command: Command):
        self._on_start = command

    def set_on_finish(self, command: Command):
        self._on_finish = command

    def do_something_important(self):
        """
        Отправитель не зависит от классов конкретных команд и получателей.
        Отправитель передаёт запрос получателю косвенно, выполняя команду.
        """
        print(f'Invoker: кто-нибудь хочет что-нибудь сделать перед тем как я начну?')
        if isinstance(self._on_start, Command):
            self._on_start.execute()

        print(f'Invoker: ...делает что-то очень важное...')

        print(f'Invoker: кто-нибудь хочет что-нибудь сделать перед тем как я закончу?')
        if isinstance(self._on_finish, Command):
            self._on_finish.execute()


if __name__ == "__main__":
    """
    Клиентский код может параметризовать отправителя любыми командами.
    """

    invoker = Invoker()
    invoker.set_on_start(SimpleCommand("Say Hi!"))
    receiver = Receiver()
    invoker.set_on_finish(ComplexCommand(
        receiver, "Send email", "Save report"))

    invoker.do_something_important()
