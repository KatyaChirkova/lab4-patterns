from abc import ABC, abstractmethod
from typing import List, Any, Iterator as TypingIterator

# Интерфейс итератора
class Iterator(ABC):
    @abstractmethod
    def has_next(self) -> bool:
        pass
    
    @abstractmethod
    def next(self) -> Any:
        pass

# Конкретный итератор для массива
class ArrayIterator(Iterator):
    def __init__(self, items: List[Any]):
        self.items = items
        self.position = 0
    
    def has_next(self) -> bool:
        return self.position < len(self.items)
    
    def next(self) -> Any:
        if self.has_next():
            item = self.items[self.position]
            self.position += 1
            return item
        raise StopIteration("No more elements in collection")

# Интерфейс коллекции
class IterableCollection(ABC):
    @abstractmethod
    def create_iterator(self) -> Iterator:
        pass

# Конкретная коллекция
class ArrayCollection(IterableCollection):
    def __init__(self):
        self._items = []
    
    def add_item(self, item: Any):
        self._items.append(item)
    
    def create_iterator(self) -> Iterator:
        return ArrayIterator(self._items)
    
    def __iter__(self):
        return ArrayIterator(self._items)

# Итератор в обратном порядке
class ReverseArrayIterator(Iterator):
    def __init__(self, items: List[Any]):
        self.items = items
        self.position = len(items) - 1
    
    def has_next(self) -> bool:
        return self.position >= 0
    
    def next(self) -> Any:
        if self.has_next():
            item = self.items[self.position]
            self.position -= 1
            return item
        raise StopIteration("No more elements in collection")

# Более практический пример - итератор для библиотеки книг
class Book:
    def __init__(self, title: str, author: str, year: int):
        self.title = title
        self.author = author
        self.year = year
    
    def __str__(self):
        return f"'{self.title}' by {self.author} ({self.year})"

class BookCollection(IterableCollection):
    def __init__(self):
        self._books = []
    
    def add_book(self, book: Book):
        self._books.append(book)
    
    def create_iterator(self) -> Iterator:
        return ArrayIterator(self._books)
    
    def create_reverse_iterator(self) -> Iterator:
        return ReverseArrayIterator(self._books)
    
    def create_year_filter_iterator(self, min_year: int = 0) -> 'YearFilterIterator':
        return YearFilterIterator(self._books, min_year)
    
    def __iter__(self):
        return ArrayIterator(self._books)

# Итератор с фильтрацией по году
class YearFilterIterator(Iterator):
    def __init__(self, books: List[Book], min_year: int):
        self.books = books
        self.min_year = min_year
        self.position = 0
        self._find_next_valid()
    
    def _find_next_valid(self):
        """Находит следующую книгу, удовлетворяющую условию"""
        while (self.position < len(self.books) and 
               self.books[self.position].year < self.min_year):
            self.position += 1
    
    def has_next(self) -> bool:
        return self.position < len(self.books)
    
    def next(self) -> Book:
        if self.has_next():
            book = self.books[self.position]
            self.position += 1
            self._find_next_valid()
            return book
        raise StopIteration("No more books matching criteria")

# Использование встроенных итераторов Python
class PythonicBookCollection:
    def __init__(self):
        self._books = []
    
    def add_book(self, book: Book):
        self._books.append(book)
    
    def __iter__(self) -> TypingIterator[Book]:
        """Итератор по всем книгам"""
        return iter(self._books)
    
    def books_by_author(self, author: str) -> TypingIterator[Book]:
        """Генератор для книг конкретного автора"""
        for book in self._books:
            if book.author.lower() == author.lower():
                yield book
    
    def recent_books(self, years: int = 10) -> TypingIterator[Book]:
        """Генератор для книг за последние N лет"""
        from datetime import datetime
        current_year = datetime.now().year
        for book in self._books:
            if book.year >= current_year - years:
                yield book

if __name__ == "__main__":
    print("=== Базовый пример итератора ===")
    collection = ArrayCollection()
    collection.add_item("First")
    collection.add_item("Second")
    collection.add_item("Third")
    
    iterator = collection.create_iterator()
    
    print("Iterating through collection:")
    while iterator.has_next():
        print(f" - {iterator.next()}")
    
    print("\n=== Пример с книгами ===")
    library = BookCollection()
    library.add_book(Book("1984", "George Orwell", 1949))
    library.add_book(Book("To Kill a Mockingbird", "Harper Lee", 1960))
    library.add_book(Book("The Great Gatsby", "F. Scott Fitzgerald", 1925))
    library.add_book(Book("Harry Potter", "J.K. Rowling", 1997))
    library.add_book(Book("The Hobbit", "J.R.R. Tolkien", 1937))
    
    print("All books:")
    book_iterator = library.create_iterator()
    while book_iterator.has_next():
        print(f" - {book_iterator.next()}")
    
    print("\nBooks in reverse order:")
    reverse_iterator = library.create_reverse_iterator()
    while reverse_iterator.has_next():
        print(f" - {reverse_iterator.next()}")
    
    print("\nBooks published after 1950:")
    year_iterator = library.create_year_filter_iterator(1950)
    while year_iterator.has_next():
        print(f" - {year_iterator.next()}")
    
    print("\n=== Pythonic итераторы ===")
    pythonic_lib = PythonicBookCollection()
    pythonic_lib.add_book(Book("1984", "George Orwell", 1949))
    pythonic_lib.add_book(Book("Animal Farm", "George Orwell", 1945))
    pythonic_lib.add_book(Book("The Great Gatsby", "F. Scott Fitzgerald", 1925))
    pythonic_lib.add_book(Book("Harry Potter", "J.K. Rowling", 1997))
    
    print("All books (using for loop):")
    for book in pythonic_lib:
        print(f" - {book}")
    
    print("\nBooks by George Orwell:")
    for book in pythonic_lib.books_by_author("George Orwell"):
        print(f" - {book}")
    
    print("\nRecent books (last 50 years):")
    for book in pythonic_lib.recent_books(50):
        print(f" - {book}")
    
    print("\n=== Использование встроенного StopIteration ===")
    try:
        test_iterator = ArrayIterator([1, 2, 3])
        while True:
            print(test_iterator.next())
    except StopIteration:
        print("Iteration completed naturally!")
