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