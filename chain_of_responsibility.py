from abc import ABC, abstractmethod
from enum import Enum

class RequestType(Enum):
    TYPE_A = 1
    TYPE_B = 2
    TYPE_C = 3

class Request:
    def __init__(self, request_type: RequestType, data: str = ""):
        self.type = request_type
        self.data = data

    def get_type(self):
        return self.type

class Handler(ABC):
    def __init__(self):
        self._next_handler = None

    def set_next_handler(self, handler):
        self._next_handler = handler
        return handler

    @abstractmethod
    def handle_request(self, request: Request):
        pass

class ConcreteHandlerA(Handler):
    def handle_request(self, request: Request):
        if request.get_type() == RequestType.TYPE_A:
            print(f"ConcreteHandlerA handled the request: {request.data}")
            return f"ConcreteHandlerA handled: {request.data}"
        elif self._next_handler is not None:
            return self._next_handler.handle_request(request)
        else:
            print("ConcreteHandlerA: No handler available")
            return None

class ConcreteHandlerB(Handler):
    def handle_request(self, request: Request):
        if request.get_type() == RequestType.TYPE_B:
            print(f"ConcreteHandlerB handled the request: {request.data}")
            return f"ConcreteHandlerB handled: {request.data}"
        elif self._next_handler is not None:
            return self._next_handler.handle_request(request)
        else:
            print("ConcreteHandlerB: No handler available")
            return None

class ConcreteHandlerC(Handler):
    def handle_request(self, request: Request):
        if request.get_type() == RequestType.TYPE_C:
            print(f"ConcreteHandlerC handled the request: {request.data}")
            return f"ConcreteHandlerC handled: {request.data}"
        elif self._next_handler is not None:
            return self._next_handler.handle_request(request)
        else:
            print("ConcreteHandlerC: No handler available")
            return None

if __name__ == "__main__":
    handlerA = ConcreteHandlerA()
    handlerB = ConcreteHandlerB()
    handlerC = ConcreteHandlerC()
    
    handlerA.set_next_handler(handlerB).set_next_handler(handlerC)
    
    requestA = Request(RequestType.TYPE_A, "Data for A")
    requestB = Request(RequestType.TYPE_B, "Data for B")
    requestC = Request(RequestType.TYPE_C, "Data for C")
    requestD = Request(RequestType(999), "Unknown type")
    
    handlerA.handle_request(requestA)
    handlerA.handle_request(requestB)
    handlerA.handle_request(requestC)
    handlerA.handle_request(requestD)
