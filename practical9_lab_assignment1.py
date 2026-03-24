class Employee:
    def __init__(self):
        self.name = ""
        self.age = 0
        self.salary = 0
        self.address = ""

    def get_input(self):
        self.name = input()
        self.age = int(input())
        self.salary = float(input())
        self.address = input()

    def display(self):
        print(self.name, self.age, self.salary, self.address)


class Manager(Employee):
    pass


managers = []

for _ in range(10):
    m = Manager()
    m.get_input()
    managers.append(m)

for m in managers:
    m.display()