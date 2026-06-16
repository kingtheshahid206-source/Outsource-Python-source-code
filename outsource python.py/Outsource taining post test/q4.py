class InvalidAgeError(Exception):
    pass
class InvalidMarksError(Exception):
    pass
n = input("Enter name: ")
a = int(input("Enter age: "))
m = int(input("Enter marks: "))
try:
    if a < 15 or a > 30:
        raise InvalidAgeError("Invalid age. Age must be between 15 and 30.")
    if m < 0 or m > 100:
        raise InvalidMarksError("Invalid marks. Marks must be between 0 and 100.")
    print("Student registered successfully!")
except InvalidAgeError as e:
    print(e)
except InvalidMarksError as e:
    print(e)
