# Dog model goes here
class Dog:
    def __init__(self, name, breed, age, last_checkup=None):
        self.name = name
        self.breed = breed
        self.age = age
        self.last_checkup = last_checkup

    def checkup(self, date):
        self.last_checkup = date
        print(f"Checking up with {self.name} on {date}")

    def birthday_celebration(self):
        self.age += 1
        print(f"{self.name} is turning {self.age}")

    def get_age(self):
        return self._age

    def set_age(self, value):
        if type(value) is int and 0 <= value:
            self._age = value
        else:
            print("Not valid age")

    age = property(get_age, set_age)


roxy = Dog("Roxy", "Chihuahua", 2, "05/09/2026")
fido = Dog("Fido", "Golden Retriever", 3, "15/10/2026")
clifford = Dog("Clifford", "Big Red", 2, "03/11/2026")

roxy.checkup("05/09/2026")
fido.birthday_celebration()
clifford.checkup("03/11/2026")
clifford.birthday_celebration()