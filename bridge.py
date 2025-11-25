from abc import ABC, abstractmethod

# Интерфейс для устройств вывода
class Device(ABC):
    @abstractmethod
    def print_data(self, data: str):
        pass

# Конкретные устройства
class Monitor(Device):
    def print_data(self, data: str):
        print(f"Displaying on monitor: {data}")

class Printer(Device):
    def print_data(self, data: str):
        print(f"Printing to paper: {data}")

# Базовый класс вывода данных
class Output(ABC):
    def __init__(self, device: Device):
        self.device = device
    
    @abstractmethod
    def render(self, data: str):
        pass

# Конкретные форматы вывода
class TextOutput(Output):
    def render(self, data: str):
        self.device.print_data(f"Text: {data}")

class ImageOutput(Output):
    def render(self, data: str):
        self.device.print_data(f"Image: [Binary data: {data}]")

if __name__ == "__main__":
    # Создание устройств
    monitor = Monitor()
    printer = Printer()
    
    # Создание комбинаций
    text_on_monitor = TextOutput(monitor)
    text_on_printer = TextOutput(printer)
    
    image_on_monitor = ImageOutput(monitor)
    image_on_printer = ImageOutput(printer)
    
    # Использование
    print("=== Вывод текста ===")
    text_on_monitor.render("Hello, world!")
    text_on_printer.render("Hello, world!")
    
    print("\n=== Вывод изображений ===")
    image_on_monitor.render("101010101")
    image_on_printer.render("101010101")
