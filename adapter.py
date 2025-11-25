from abc import ABC, abstractmethod

# Target
class Logger(ABC):
    @abstractmethod
    def log(self, message: str):
        pass

# Adaptee
class ExternalLogger:
    def log_message(self, msg: str):
        print(f"External log: {msg}")

# Adapter
class LoggerAdapter(Logger):
    def __init__(self, external_logger: ExternalLogger):
        self.external_logger = external_logger
    
    def log(self, message: str):
        # Адаптируем метод log к logMessage
        self.external_logger.log_message(message)

if __name__ == "__main__":
    # Использование
    external_logger = ExternalLogger()
    logger = LoggerAdapter(external_logger)

    logger.log("This is a test message.")
