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

   def device_info(self):
      print(f"Device name: {self.name}")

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

# light.device_info()
# chair.device_info()

me = User("PythonLearner")
me.add_device(light) # Aggregation
me.add_device(chair) # Aggregation

me.user_info()

plug = SmartPlug("SuperVolt", "SN-990") # Composition

plug.smartPlug_info()
print('-----------------------------------------------')

# ==============================================
# Hospital Example

class Doctor:
   def __init__(self, name, specialty):
      self.name = name
      self.specialty = specialty

   def doctor_info(self):
      print(f"Doctor name: {self.name}\nSpecialty: {self.specialty}")

class RecordSystem:
   def __init__(self):
      self.status = 'Online'

class Hospital:
   def __init__(self, name):
      self.name = name
      self.doctors = []
      self.records = RecordSystem()

   def add_doctor(self, doctor):
      self.doctors.append(doctor)

doc_smith = Doctor("Dr. Smith", 'MBBS')
general_hospital = Hospital("General Hospital")

general_hospital.add_doctor(doc_smith)

print(f"Hospital: {general_hospital.name}")
print(f"Record System: {general_hospital.records.status}")
print(f"Doctors available: {general_hospital.doctors[0].name}")
print('-----------------------------------------------')
# ============================================================
# Task 3: The Multimedia System (Nested Composition)
# The Concept: Composition isn't always one level deep. In this task, you'll practice "Deep Composition" where deleting the top-level object triggers a chain reaction.

# The Challenge: Create a Computer class.

# A Computer is composed of one Motherboard and two RAM sticks.

# The Motherboard itself must be composed of one CPU.

# Constraint: All these components must be instantiated inside the Computer class.

# Add a status() method to the Computer that prints the specs of the Motherboard, the CPU, and the total RAM capacity.

class CPU:
    def __init__(self, model):
        self.model = model

class Motherboard:
    def __init__(self, brand, cpu_model):
        self.brand = brand
        self.cpu = CPU(cpu_model)

class RAM:
    def __init__(self, size):
        self.size = size

class Computer:
    def __init__(self, brand, cpu_model, ram_size):
        self.brand = brand
        self.motherboard = Motherboard(brand, cpu_model)
        self.ram_sticks = [RAM(ram_size//2), RAM(ram_size//2)]
    
    def status(self):
        total_ram = sum(ram.size for ram in self.ram_sticks)
        print(f"Computer: {self.brand}")
        print(f"Motherboard: {self.motherboard.brand}")
        print(f"CPU: {self.motherboard.cpu.model}")
        print(f"RAM: {total_ram} GB")


pc = Computer("Gaming Rig", "i9", 32)
pc.status()
print("================================================")
# ======================================================
# Task 4: The Sports League (Complex Aggregation)
# The Concept: Objects often belong to multiple containers. This tests your ability to manage references without duplicating data.

# The Challenge:

# Create a Player class (attributes: name, skill_level).

# Create a Team class (attribute: team_name) that can aggregate multiple Player objects.

# Create a League class that aggregates multiple Team objects.

# The Twist: Write a method in League called get_all_stars() that returns a list of all players from all teams who have a skill_level > 90.

# Validation: Demonstrate that if a Team is removed from the League, the Players still exist and can be moved to a different team.
# ======================================================
class Player:
    def __init__(self, name, skill_level):
        self.name = name
        self.skill_level = skill_level
    
    def player_info(self):
        print(f'Player name: {self.name}\nSkill level: {self.skill_level}')

class Team:
    def __init__(self, team_name):
        self.team_name = team_name
        self.players = []
    
    def add_player(self, player):
        self.players.append(player)
    
    def team_info(self):
        print(f"Team name: {self.team_name}")
        for player in self.players:
            print(player.name)
    
class League:
    def __init__(self, league_name):
        self.league_name = league_name
        self.teams = []

    def add_team(self, team):
        self.teams.append(team)
    
    def get_all_stars(self):
        stars = []
        for team in self.teams:
            for player in team.players:
                if player.skill_level > 90:
                    stars.append(player.name)
        
        return stars

# Setup
p1 = Player("Messi", 94)
p2 = Player("Ronaldo", 99)
p3 = Player("Junior", 80)

t1 = Team("All-Stars")
t1.add_player(p1)
t1.add_player(p2)
t1.add_player(p3)

my_league = League("World League")
my_league.add_team(t1)

print(f"Stars in {my_league.league_name}: {my_league.get_all_stars()}")

print("================================================")
# ======================================================
# Task 5: The Smart Home (The Hybrid Model)
# The Concept: Real-world systems use both patterns. This task forces you to decide which is which.

# The Challenge: Build a SmartHome system with the following logic:

# Composition: A SmartHome has a SecuritySystem. The security system is hard-wired; it cannot exist without the house.

# Aggregation: A SmartHome has a list of SmartDevices (like a SmartBulb or SmartPlug). These devices are "plug-and-play" and can be moved to a different house.

# Requirements:

# The SecuritySystem should have an armed status (True/False).

# The SmartHome should have a method emergency_protocol() that arms the SecuritySystem and turns on all SmartDevices.
# ======================================================
class SecuritySystem:
    def __init__(self):
        self.armed = False

class SmartDevice:
    def __init__(self, device_type):
        self.device_type = device_type
        self.is_on = False
    
    def turn_on(self):
        self.is_on = True

class SmartHome:
    def __init__(self):
        self.security = SecuritySystem()
        self.devices = []
    
    def install_device(self, device):
        self.devices.append(device)
    
    def emergency_protocol(self):
        self.security.armed = True
        for device in self.devices:
            device.turn_on()
        print("Emergency Protocol Active: Security Armed and all devices ON.")

# Execution
house = SmartHome()
bulb = SmartDevice("Bulb") # Independent object

house.install_device(bulb)
house.emergency_protocol()
print("================================================")
# ======================================================
# Task 6: The Virtual File System (Recursive Composition)
# In this scenario, a Folder contains File objects. However, a Folder can also contain other Folder objects. This is "Deep Composition"—if you delete the root folder, everything inside it should be unreachable.
# 1. Class: File
# Attributes:

# name: (String) The filename.

# size: (Integer) Size in KB.

# Methods:

# display(): Prints the file name and size.

# 2. Class: Folder
# Attributes:

# name: (String) The folder name.

# content: (List) A list that can hold both File and Folder objects.

# Methods:

# add_item(item): Appends a File or Folder to the content list.

# get_total_size(): The Logic Challenge. This method must sum the size of all files and trigger the get_total_size() of any nested folders (Recursion).

# show_structure(indent=0): Prints the folder names and file names with indentation to show hierarchy.
# ======================================================
class File:
    def __init__(self, name, size):
        self.name = name
        self.size = size
    
    def display(self):
        print(f"file: {self.name}\nSize: {self.size } KB")

class Folder:
    def __init__(self, name):
        self.name = name
        self.content = []

    def add_item(self, item):
        self.content.append(item)
    
    def get_total_size(self):
        total_size = 0
        for item in self.content:
            if isinstance(item, File):
                total_size += item.size
            elif isinstance(item, Folder):
                total_size += item.get_total_size()

        return total_size
    
    def show_structure(self, indent=0):
        print("  " * indent + f"[{self.name}]")
        for item in self.content:
            if isinstance(item, File):
                print("  " * (indent + 1) + f"- {item.name}")
            else:
                item.show_structure(indent + 1)

# Usage
root = Folder("C:")
docs = Folder("Documents")
pic = File("vacation.jpg", 500)
note = File("notes.txt", 10)

docs.add_item(note)
root.add_item(docs)
root.add_item(pic)

root.show_structure()
print(f"Total Size: {root.get_total_size()}KB")
print("================================================")
# ======================================================
class Professor:
    def __init__(self, name, emp_id):
        self.name = name
        self.id = emp_id
    
    def __str__(self):
        return f"Emp ID: {self.id}\nPro. Name: {self.name}"
    
class Department:
    def __init__(self, name):
        self.name = name
        self.staff = []
    
    def assign_professor(self, professor):
        self.staff.append(professor)
    
    def list_staff(self):
        return [professor.name for professor in self.staff]

class University:
    def __init__(self, uni_name):
        self.uni_name = uni_name
        self.depts = {}

    def create_department(self, name):
        department = Department(name)
        self.depts[name] = department
    
    def hire_to_dept(self, dept_name, professor):
        if dept_name in self.depts:
            department = self.depts[dept_name]
            department.assign_professor(professor)

# Usage
prof_khan = Professor("Dr. Khan", 101) # Independent object

my_uni = University("Global Tech")
my_uni.create_department("CS")
my_uni.hire_to_dept("CS", prof_khan)

print(f"University: {my_uni.uni_name}")
print(f"Staff in CS: {my_uni.depts['CS'].staff[0].name}")

print("================================================")
# ======================================================
# Task 8: The Global Banking Engine
# 1. Class: Account (The Data Container)
# Attributes:

# account_number: (String) Unique ID.

# balance: (Float) Starting at 0.0.

# account_type: (String) e.g., "Savings" or "Checking".

# Methods:

# deposit(amount): Increases balance.

# withdraw(amount): Decreases balance if funds are sufficient; otherwise, prints "Insufficient funds".

# 2. Class: Customer (The Independent Entity)
# Attributes:

# name: (String)

# customer_id: (String)

# accounts: (List) To hold Account objects.

# Methods:

# add_account(account_obj): Aggregates an account to the customer’s profile.

# get_total_balance(): Returns the sum of balances across all their accounts.

# 3. Class: BankBranch (The Component)
# Attributes:

# branch_code: (String)

# branch_accounts: (List) A list of all Account objects managed by this branch.

# Methods:

# issue_account(acc_type, initial_deposit): Creates a new Account object (Composition) and returns it.

# 4. Class: Bank (The Controller)
# Attributes:

# bank_name: (String)

# branches: (Dictionary) Key: branch_code, Value: BankBranch object.

# Methods:

# open_branch(code): Instantiates a BankBranch (Composition).

# The Logic Peak - transfer(from_acc, to_acc, amount):

# Accepts two Account objects.

# Logic: If from_acc has enough money, withdraw from one and deposit into the other.
# ======================================================
class Account:
    def __init__(self, acc_num, balance, acc_type):
        self.acc_num = acc_num
        self.balance = balance
        self.acc_type = acc_type
    
    def deposit(self, amount):
        self.balance += amount
    
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            return True
        print("Insufficient funds!")
        return False

class Customer:
    def __init__(self, name, cust_id):
        self.name = name
        self.cid = cust_id
        self.accounts = []
    
    def add_account(self, account):
        if account in self.accounts:
            print("An account with this info already exist")
        self.accounts.append(account)
    
    def get_total_balance(self):
        return sum(account.balance for account in self.accounts)

class BankBranch:
    def __init__(self, branch_code):
        self.branch_code = branch_code
        self.branch_accounts = []
    
    def issue_account(self, acc_num, balance, acc_type):
        account = Account(acc_num, balance, acc_type)
        self.branch_accounts.append(account)
        return account

class Bank:
    def __init__(self, name):
        self.name = name
        self.branches = {}
    
    def open_branch(self, code):
        self.branches[code] = BankBranch(code)
    
    def transfer(self, from_acc, to_acc, amount):
        if from_acc.withdraw(amount):
            to_acc.deposit(amount)
        print(f"Transferred ${amount} from {from_acc.acc_num} to {to_acc.acc_num}")

# --- Execution ---

# 1. Setup Bank and Branches
my_bank = Bank("Iron Bank")
my_bank.open_branch("NYC-001")

# 2. Setup Customer
user_alice = Customer("Alice", "C789")

# 3. Issue Account via Branch (Composition)
branch = my_bank.branches["NYC-001"]
acc1 = branch.issue_account("ACC-101", 500, "Savings")
acc2 = branch.issue_account("ACC-102", 100,  "Checking")

# 4. Link Accounts to Customer (Aggregation)
user_alice.add_account(acc1)
user_alice.add_account(acc2)

# 5. Perform Transaction
my_bank.transfer(acc1, acc2, 100)

print(f"{user_alice.name}'s Total Balance: ${user_alice.get_total_balance()}")
# ======================================================

