# def say_hi(name: str):
#    print(f"hi there, {name}")

# def say_by(name: str):
#    print(f"by {name}")

# def call_function(greet_func):
#    return greet_func("Khan")

# call_function(say_hi)
# call_function(say_by)


# #================ decorator ================
# print("")
# #===========================================
# def parent(num):
#     def first_child():
#         return "Hi, I'm Elias"

#     def second_child():
#         return "Call me Ester"

#     if num == 1:
#         return first_child
#     else:
#         return second_child
    
# first = parent(1)
# print(first())

#===========================================
print("")
#===========================================
#----------- (1) ----------
# from decorators import  do_twice #--> from the module file decorators.py

# @do_twice
# def greet(name):
#    print(f"Hello {name}")

# greet("world")
# #===========================================
# print("")
# #===========================================
# # passing arguments to the decorator
# @do_twice
# def return_greetings(name):
#    print("creating greetings")
#    return f'hi {name}'

# hi_returned = return_greetings('Adam')

# print(return_greetings.__name__)
# this line above returns the name of the decorater instead of its own name. 
# it means it is a bit confused because it is passed to the decorator and then 
# it loss it's identity in the inside the wrapper_do_twice function in 
# order to solve this we will use the @wraps(func) decorator from the 
# functools to preseve the identiy of the main funciton... 
# in our case return_greetings() 
# in order to do so you change in the decortor and include the functools.wraps(func).

# ======================================
print()
from decorators import timer

@timer
def waste_some_time(num_times):
   for _ in range(num_times):
      sum([number**2 for number in range(10000)])

waste_some_time(1)
waste_some_time(100)

# ========================================

