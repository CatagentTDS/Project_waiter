from abc import ABC, abstractmethod


class Person(ABC):
    def __init__(self, name, age):
        self._name, self._age = name, age

    @property
    def name(self): return self._name

    @property
    def age(self): return self._age

    @age.setter
    def age(self, v):
        if not 0 < v < 120: raise ValueError(f"возраст: {v}")
        self._age = v

    @abstractmethod
    def income(self): ...


class Student(Person):
    def __init__(self, name, age, stipend=0):
        super().__init__(name, age)
        self._stipend = stipend

    @property
    def stipend(self): return self._stipend

    @stipend.setter
    def stipend(self, v):
        if v < 0: raise ValueError("стипендия < 0")
        self._stipend = v

    def income(self): return self._stipend


class Worker(Person):
    def __init__(self, name, age, rate=0, hours=0):
        super().__init__(name, age)
        self._rate, self._hours = rate, hours

    @property
    def rate(self): return self._rate

    @property
    def hours(self): return self._hours

    @hours.setter
    def hours(self, v):
        if not 0 <= v <= 300: raise ValueError(f"часы: {v}")
        self._hours = v

    def income(self): return self._rate * self._hours


class WorkingStudent(Student, Worker):
    def __init__(self, name, age, stipend=0, rate=0, hours=0):
        Person.__init__(self, name, age)
        self._stipend, self._rate, self._hours = stipend, rate, hours

    def income(self):
        return Student.income(self) + Worker.income(self)


if __name__ == "__main__":
    people = [
        Student("Аня", 20, stipend=3000),
        Worker("Борис", 35, rate=500, hours=160),
        WorkingStudent("Вера", 22, stipend=3000, rate=400, hours=80),
    ]
    for p in people:
        print(f"  {p.name:2} - {p.income():.2f} ₽")
    print(f"  Итого: {sum(p.income() for p in people):.2f} ₽")
