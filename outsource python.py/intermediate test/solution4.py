class UnderAgeError(Exception):
    pass
class InvalidAgeError(Exception):
    pass
class AgeVerification:
    def __init__(self):
        self._age = None

    def set_age(self, age):
        try:
            if age < 0:
                raise InvalidAgeError("Age cannot be negative.")
            elif age < 18:
                raise UnderAgeError("You are underage.")
            else:
                print("Access granted.")
    except Exception as e:
        print(e) 
    print("Age verification complete.")      
    obj=AgeVerification()
    obj.set_age(-5)
    obj.set_age(15)
    obj.set_age(25)
    obj.set_age(100)