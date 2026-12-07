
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


'''class counter:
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
print(b.value)'''
#OOPS Class and Object 
'''def__init__(self,name,job,address)
 self.name=name
 self.job=job
 self.address=address'''
'''class human:
    def __init__(self,name,job,address):
        self.name=name
        self.job=job
        self.address=address
    def display(self):
        print("Name:",self.name)
        print("Job:",self.job)
        print("Address:",self.address)
a = human("Sneha", "Data Scientist", "Jaipur")
a.display()        
hasattr(a,"name")'''

'''class car:
    def __init__(self, model,brand,fuel_type,price):
        self.model=model
        self.brand=brand
        self.fuel_type=fuel_type
        self.price=price
    def display(self):
        print("Model:",self.model)
        print("Brand:",self.brand)
        print("Fuel Type:",self.fuel_type)
        print("Price:",self.price)
    def discount(self, discount_percent):
        discount_amount = self.price * discount_percent / 100
        final_price = self.price - discount_amount

        print("Discount:", discount_amount)
        print("Final Price:", final_price)
    
a=car("MODEL s","Tesla","Electric",79999)

a.display()            
a.discount(10)'''

# inHERITANCE

'''class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating.")
class Dog(Animal):
    def bark(self):
        print(f"{self.name} is barking.")
dog = Dog("Buddy")
dog.eat()
dog.bark()'''    

#single inheritance
'''class Animal:
    def speak(self):
        print("Animal speaks")
class dog(Animal):
    def speak(self):
        print("Dog barks")
d = dog()
d.speak()'''

#multiple inheritance
'''class flyer:
    def fly(self):
        print("flying")
class swimmer:
    def swim(self):
        print("swimming")
class duck(flyer, swimmer):
    def quack(self):
        print("quacking")
duck = duck()
duck.fly()      
duck.swim()
#Multilevel inheritance
class animal:
    def speak(self):
        print("Animal speaks")
class dog(animal):
    def bark(self):
        print("Dog barks")
class puppy(dog):
    def weep(self):
        print("Puppy weeps")
d = puppy()
d.speak()
d.bark()
d.weep() '''   
#Hibrid inheritance
class animal:
    def speak(self):
        print("Animal speaks")
class dog(animal):
    def bark(self):
        print("Dog barks") 
class cat(animal):
    def meow(self):
        print("Cat meows")
class hybrid(dog, cat):
    def hybrid_sound(self):
        print("Hybrid sound")
d = hybrid()
d.speak()
d.bark()
d.meow()
d.hybrid_sound()
        

