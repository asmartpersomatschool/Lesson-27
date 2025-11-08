#Write a program to create a class with the name Student and perform the following tasks - 1. Declare a variable grade 2. Print a sentence inside the class 3. Create an object of class student and see the output
class Student:
    grade = 10
    print("This sentence is printed when the class is defined or run directly.")
    def display_message(self):
        print(f"The student's grade is {self.grade}.")
print("\nCreating an object of the Student class now:")
student_object = Student()
student_object.display_message()
#Write a program to create a class Vehicle and perform the following tasks - 1. Create an __init__ method with arguments - max_speed and mileage 2. Create an object of class Vehicle and pass the maximum speed and mileage of the car 3. Print the values of max_speed and mileage by using the object
class Vehicle:
    def __init__(self, max_speed, mileage):
       self.max_speed = max_speed
       self.mileage = mileage
car_object = Vehicle(200,15)
print(f"Vehicle Maximum Speed: {car_object.max_speed} km/h")
print(f"Vehicle Mileage: {car_object.mileage} mpg")
#Write a program to create a class Parrot and perform the following tasks - 1. Create a class variable species 2. Create a __init__ method that has instance variables - name and age 3. Create instances of class Parrot, passing arguments as well 4. Print Class variable by accessing it 5. Print Instance variables as well
class Parrot:
    species = "Bird"
    def __init__(self, name, age):
        self.name = name
        self.age = age
parrot1 = Parrot("Blu", 10)
parrot2 = Parrot("Woo", 15)
print(f"All parrots belong to the species: {Parrot.species}")
print(f"Parrot 1 species access via object: {parrot1.species}")
print("\nParrot 1 Details:")
print(f"Name: {parrot1.name}, Age: {parrot1.age}")
print("\nParrot 2 Details:")
print(f"Name: {parrot2.name}, Age: {parrot2.age}")