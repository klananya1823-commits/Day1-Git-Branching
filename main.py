
# Structural Design Patterns Project

# 1. Singleton Pattern
class Singleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance


# 2. Factory Pattern
class NotificationFactory:
    @staticmethod
    def create_notification(notification_type):
        if notification_type == "email":
            return EmailNotification()
        elif notification_type == "sms":
            return SMSNotification()
        else:
            raise ValueError("Invalid notification type")


class EmailNotification:
    def send(self, message):
        print("Email:", message)


class SMSNotification:
    def send(self, message):
        print("SMS:", message)


# 3. Observer Pattern
class Observer:
    def update(self, message):
        pass


class User(Observer):
    def __init__(self, name):
        self.name = name

    def update(self, message):
        print(self.name, "received:", message)


class NotificationService:
    def __init__(self):
        self.observers = []

    def subscribe(self, observer):
        self.observers.append(observer)

    def notify(self, message):
        for observer in self.observers:
            observer.update(message)


# Main Program
if __name__ == "__main__":
    print("STRUCTURAL DESIGN PATTERNS")

    # Singleton demonstration
    obj1 = Singleton()
    obj2 = Singleton()
    print("Singleton:", obj1 is obj2)

    # Factory demonstration
    notification = NotificationFactory.create_notification("email")
    notification.send("Welcome to our project!")

    # Observer demonstration
    service = NotificationService()
    service.subscribe(User("Ananya"))
    service.subscribe(User("Student"))
    service.notify("New notification received!")
