# observer_pattern.py

class Observer:
    def update(self, message):
        pass

class Subject:
    def _init_(self):
        self._observers = []

    def add_observer(self, observer):
        self._observers.append(observer)

    def remove_observer(self, observer):
        self._observers.remove(observer)

    def notify_observers(self, message):
        for observer in self._observers:
            observer.update(message)


class StudentObserver(Observer):
    def _init_(self, name):
        self.name = name

    def update(self, message):
        print(f"{self.name} received notification: {message}")