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