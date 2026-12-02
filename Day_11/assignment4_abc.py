from abc import ABC, abstractmethod


class Notifier(ABC):
    registry: list = []  

    def __init_subclass__(cls, **kwargs) -> None:  
        super().__init_subclass__(**kwargs)
        Notifier.registry.append(cls.__name__)

    @abstractmethod
    def send(self, message: str) -> bool: ...

    @abstractmethod
    def channel_name(self) -> str: ...

    def deliver(self, message: str) -> bool:  
        print(f'via {self.channel_name()}')
        return self.send(message)

    def __repr__(self) -> str:
        return 'Notifier()'


class EmailNotifier(Notifier):
    def send(self, message: str) -> bool:
        print(f'EMAIL: {message}')
        return True

    def channel_name(self) -> str:
        return 'email'

    def __repr__(self) -> str:
        return 'EmailNotifier()'


class SMSNotifier(Notifier):
    def send(self, message: str) -> bool:
        print(f'SMS: {message}')
        return True

    def channel_name(self) -> str:
        return 'sms'

    def __repr__(self) -> str:
        return 'SMSNotifier()'


class PushNotifier(Notifier):  
    def channel_name(self) -> str:
        return 'push'

    def __repr__(self) -> str:
        return 'PushNotifier()'


# ---- Task 1 ----
print(EmailNotifier().deliver('Sprint review at 3pm'))  
try:
    PushNotifier()
except TypeError as e:
    print(e)


# ---- Task 2 ----
def broadcast(notifiers: list[Notifier], message: str) -> int:
    return sum(n.deliver(message) for n in notifiers)


print(broadcast([EmailNotifier(), SMSNotifier(), EmailNotifier()], 'Deploy done'))  

print(Notifier.registry)  
