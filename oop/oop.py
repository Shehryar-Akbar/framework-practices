class Book:
   def __init__(self, title, author):
      self.title = title
      self.author = author

   def info(self):
      print(f"Title: {self.title}\nAuthor: {self.author}")

class Library:
   def __init__(self, name, books=None):
      self.name = name
      self.books = books if books else []
   
   def books_info(self):
      return [book.title for book in self.books]

b1 = Book('First Book', 'First Author')
b2 = Book('Second Book', 'Second Author')
b3 = Book('Third Book', 'Third Author')
books_list = [b1, b2, b3]

Lib_first = Library('First Library', books_list)
books = Lib_first.books_info()
for book in books:
   print(book)
print('-----------------------------------------------')
# =============================================
class CPU:
   def __init__(self, cores):
      self.cores = cores
   
class RAM:
   def __init__(self, size):
      self.size = size

class Computer:
   def __init__(self, name, cores, ram_size):
      self.name = name
      self.RAM = RAM(ram_size)
      self.CPU = CPU(cores)
   
   def specs(self):
      print (f"Computer Name: {self.name}\nRAM: {self.RAM.size} GBs\nCPU: {self.CPU.cores} Cores")
   
computer = Computer('Dell xps', 7, 4)
computer.specs()
print('-----------------------------------------------')
# ==============================================
# mix tasks
class Device:
   def __init__(self, name):
      self.name = name

class CircuitBoard:
   def __init__(self, serial):
      self.serial = serial

class User:
   def __init__(self, user_name):
      self.user_name = user_name
      self.devices = []

   def add_device(self, device):
      self.devices.append(device)

   def user_info(self):
      print(f"User: {self.user_name}")
      print(f"Devices the user has:")
      for device in self.devices:
         print(device.name)


class SmartPlug:
   def __init__(self, brand, serial):
      self.brand = brand
      self.circuit_board = CircuitBoard(serial)
   
   def smartPlug_info(self):
      print(f"Plug name: {self.brand}")
      print(f"Circuit board: {self.circuit_board.serial}")

# Implementation
light = Device("Living Room Light")
chair = Device("Dining Chair")

me = User("PythonLearner")
me.add_device(light) # Aggregation
me.add_device(chair) # Aggregation

me.user_info()

plug = SmartPlug("SuperVolt", "SN-990") # Composition

plug.smartPlug_info()
print('-----------------------------------------------')
