from abc import ABC, abstractmethod

class Animal(ABC):  # Abstract class
    @abstractmethod
    def speak(self):
        pass  # Must be defined in child classes

class Dog(Animal):
    def speak(self):
        print("Woof")

dog = Dog()
dog.speak()
