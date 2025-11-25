import unittest
from strategy import Sorter, BubbleSortStrategy, QuickSortStrategy, SelectionSortStrategy
from chain_of_responsibility import ConcreteHandlerA, ConcreteHandlerB, ConcreteHandlerC, Request, RequestType
from iterator import Book, BookCollection, ArrayIterator
from proxy import DatabaseProxy, VirtualDatabaseProxy
from bridge import Monitor, Printer, TextOutput, ImageOutput
from adapter import LoggerAdapter, ExternalLogger

class TestPatterns(unittest.TestCase):

    def test_strategy_pattern(self):
        """Тест паттерна Стратегия"""
        sorter = Sorter()
        test_array = [3, 1, 4, 1, 5]
        
        sorter.set_strategy(BubbleSortStrategy())
        result = sorter.sort_array(test_array)
        self.assertEqual(result, [1, 1, 3, 4, 5])
        
        sorter.set_strategy(QuickSortStrategy())
        result = sorter.sort_array(test_array)
        self.assertEqual(result, [1, 1, 3, 4, 5])

    def test_chain_of_responsibility_pattern(self):
        """Тест паттерна Цепочка обязанностей"""
        handlerA = ConcreteHandlerA()
        handlerB = ConcreteHandlerB()
        handlerC = ConcreteHandlerC()
        handlerA.set_next_handler(handlerB).set_next_handler(handlerC)
        
        requestA = Request(RequestType.TYPE_A, "Test A")
        requestB = Request(RequestType.TYPE_B, "Test B")
        
        # Проверяем что запросы обрабатываются правильными обработчиками
        self.assertIsNotNone(handlerA.handle_request(requestA))
        self.assertIsNotNone(handlerA.handle_request(requestB))

    def test_iterator_pattern(self):
        """Тест паттерна Итератор"""
        collection = BookCollection()
        collection.add_book(Book("Book1", "Author1", 2000))
        collection.add_book(Book("Book2", "Author2", 2010))
        
        iterator = collection.create_iterator()
        books = []
        while iterator.has_next():
            books.append(iterator.next())
        
        self.assertEqual(len(books), 2)
        self.assertEqual(books[0].title, "Book1")

    def test_proxy_pattern(self):
        """Тест паттерна Прокси"""
        user_proxy = DatabaseProxy("user")
        admin_proxy = DatabaseProxy("admin")
        
        # Пользователь не должен иметь доступ
        result_user = user_proxy.query("SELECT * FROM users")
        self.assertIsNone(result_user)
        
        # Админ должен иметь доступ
        result_admin = admin_proxy.query("SELECT * FROM users")
        self.assertIsNotNone(result_admin)

    def test_bridge_pattern(self):
        """Тест паттерна Мост"""
        monitor = Monitor()
        printer = Printer()
        
        text_output = TextOutput(monitor)
        image_output = ImageOutput(printer)
        
        # Проверяем что методы выполняются без ошибок
        try:
            text_output.render("Test text")
            image_output.render("101010")
            success = True
        except:
            success = False
            
        self.assertTrue(success)

    def test_adapter_pattern(self):
        """Тест паттерна Адаптер"""
        external_logger = ExternalLogger()
        adapter = LoggerAdapter(external_logger)
        
        # Проверяем что адаптер работает
        try:
            adapter.log("Test message")
            success = True
        except:
            success = False
            
        self.assertTrue(success)

if __name__ == '__main__':
    unittest.main()
