
'''class car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def describe(self):
        print(self.color, self.brand)

car1 = car("toyota", "red")
car2 = car("tata", "white")

car2.describe()
car1.describe()

print(car1.brand)
print(car2.brand)'''


class counter:
    def __init__(self):
        self.value=0
    def add(self):

        self.value+=1
a =counter()
b =counter()
a.add()
a.add()
b.add()
print(a.value)
print(b.value)
