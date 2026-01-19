import math
from abc import ABC, abstractmethod

# Question 1
class BankAccount:
    def __init__(self,account_number, owner_name, balance):
        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = balance
    
    def deposit(self, amount):
        self.balance += amount
        print(f"amount deposited is {self.balance}")

    def withdraw(self, amount):
        self.balance = self.balance - amount
        print(f"balance is {self.balance}")

    def checkbalance(self):
        print(f"Account Balance: {self.balance}")

acc1 = BankAccount("1223","Aamya",5000)
acc1.checkbalance()
acc1.deposit(200)
acc1.withdraw(300)
acc1.checkbalance()

#Question 2
class Book:
    count = 0
    def __init__(self,title,author,reviews=None):
        self.title = title
        self.author = author
        self.reviews = [] if reviews is None else reviews
    
    def Add_review (self,review):
        self.reviews.append(review)
        Book.count += 1
        print("Review Added!")
    
    def county (self):
        print(Book.count)

    def display (self):
        print(self.reviews)

book1 = Book("seasons","Aamya")
book1.Add_review("Greattt!")
book1.county()
book1.display()

#Question 3
class Student:
    def __init__(self, name, roll_no, marks):
        self.set_name(name)
        self.set_roll_no(roll_no)
        self.set_marks(marks)
    
    def get_marks(self):
        return self._marks
    def get_name(self):
        return self._name
    def get_roll_no(self):
        return self._roll_no

    def set_marks (self,value):
        if value >= 0:
            self._marks = value
        else:
            print("Error: Marks cannot be negative!")

    def set_name (self,name_value):
        if name_value != "":
            self._name = name_value
        else:
            print("Error: Name cannot be empty!")
    
    def set_roll_no (self,roll_no_value):
        if roll_no_value <= 100 and roll_no_value >0:
            self._roll_no = roll_no_value
        else:
            print("Error: Roll number has to be between 1 and 100!")

# Create a valid student
s1 = Student("Alice", 50, 85)
print(f"Student: {s1.get_name()}, Roll No: {s1.get_roll_no()}, Marks: {s1.get_marks()}")

# Try to set an invalid roll number
s1.set_roll_no(150) 

# Try to create a student with negative marks
s2 = Student("Bob", 10, -5)

#Question 4
class Shape:
    def area(self):
        print("We are talking shapes")

class Circle (Shape):
    def __init__ (self,radius):
        self.radius = radius

    def area(self):
        return math.pi * (self.radius ** 2)

class Rectangle (Shape):
    def __init__ (self,side1, side2):
        self.side1 = side1
        self.side2 = side2
    def area(self):
        return self.side1 * self.side2

class Triangle (Shape):
    def __init__ (self,height, base):
        self.height = height
        self.base = base
    def area(self):
        return (self.height * self.base)/2

s1 = Rectangle(50, 85)
print(s1.area())
s2 = Triangle(50, 85)
print(s2.area())
s3 = Circle(5)
print(s3.area())

## Question 5
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

class Car(Vehicle):
    def __init__(self,brand, model,seat_num):
        super().__init__(brand, model)
        self.seat_num = seat_num

class Bike(Vehicle):
    def __init__(self,brand, model, engine_cc):
        super().__init__(brand, model)
        self.engine_cc = engine_cc
# Create the car object here
my_car = Car("toyota","a",4)

# Print the brand here
print(my_car.seat_num)


## Question 6
class Employee(ABC):
    @abstractmethod
    def calculate_salary(self):
        pass

class Intern(Employee):
    def calculate_salary(self):
        print("salary is stipned")
        return 1000

class FullTimeEmployee(Employee):
    def calculate_salary(self):
        print("salary is 10,000,000")
        return 10000000

class Contract(Employee):
    def calculate_salary(self):
        print("salary is 10,000")
        return 10000
intern = Intern()
print(f"Intern Salary: {intern.calculate_salary()}")

## Question 7
class Person:
    def __init__(self, name,age = None, address = None):
        self.name = name
        self.age = age
        self.address = address

p1 = Person("Aamya")
p2 = Person("Aamya",23)
p3 = Person("Aamya",23,"Melb")

print(p1.name)
print(p1.age)
print(p1.address)

print(p2.name)
print(p2.age)
print(p2.address)

print(p3.name)
print(p3.age)
print(p3.address)

## Question 8
class Player:
    player_count = 0
    def __init__(self, name, level):
        self.name = name
        self.level = level
        Player.player_count = Player.player_count +1

p1 = Player("abc", 2)
p1 = Player ("cdd", 3)
print(Player.player_count)

## Question 9 
class Herbivore:
    def __init__(self,food_type):
        self.food_type = food_type
    def eat_plants(self):
        print("All green")

class Carnivore:
    def __init__(self,food_type):
        self.food_type = food_type
    def eat_nonveg(self):
        print("All non veg")

class Omnivore:
    def __init__(self,food_type):
        self.food_type = food_type
    def eat_all(self):
        print("I eat everything")

class Bear(Herbivore,Carnivore,Omnivore):
    def __init__(self,food_type):
        self.food_type = food_type
    
my_bear = Bear("meat")
my_bear.eat_all()
my_bear.eat_plants()
