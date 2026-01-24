from dataclasses import dataclass

@dataclass
class Person:
   """
   The dataclass decorator automatically creates the __init__, __repr__ and 
   __eq__ dunder methods for the class...
   """
   name: str
   age: int
   phone: int

obj1 = Person('Khan', 23, 123456)
print(repr(obj1))
print('name: ', obj1.name)
print('age: ', obj1.age)
print('phone: ', obj1.phone)

obj2 = Person('Jan', 23, 654321)

print(obj1 == obj2)

# the given below is the output of the above code when you run it...
# ---------- OutPut ------------
# Person(name='Khan', age=23, phone=123456)
# name:  Khan
# age:  23
# phone:  123456
# False

# ===============================================================================
# You can also add your own methods to the same class if you want...

