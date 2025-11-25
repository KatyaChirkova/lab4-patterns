from abc import ABC, abstractmethod
import time
from typing import List, Dict, Any

# Интерфейс работы с базой данных
class Database(ABC):
    @abstractmethod
    def query(self, sql: str) -> Any:
        pass
    
    @abstractmethod
    def connect(self) -> bool:
        pass

# Реальный класс базы данных
class RealDatabase(Database):
    def __init__(self):
        self._is_connected = False
    
    def connect(self) -> bool:
        print("Connecting to real database...")
        time.sleep(2)  # Имитация долгого подключения
        self._is_connected = True
        print("Connected to database!")
        return True
    
    def query(self, sql: str) -> Any:
        if not self._is_connected:
            raise ConnectionError("Database not connected")
        
        print(f"Executing query: {sql}")
        time.sleep(1)  # Имитация выполнения запроса
        
        # Имитация возврата результатов
        if "SELECT" in sql.upper():
            return [{"id": 1, "name": "John"}, {"id": 2, "name": "Jane"}]
        elif "INSERT" in sql.upper():
            return {"rows_affected": 1}
        else:
            return {"result": "success"}

# Прокси с проверкой доступа
class DatabaseProxy(Database):
    def __init__(self, user_role: str = "user"):
        self._real_database = None
        self.user_role = user_role
        self._allowed_roles = ["admin", "superuser"]
    
    def connect(self) -> bool:
        # Отложенная инициализация
        if self._real_database is None:
            self._real_database = RealDatabase()
        return self._real_database.connect()
    
    def query(self, sql: str) -> Any:
        # Проверка прав доступа
        if self.user_role not in self._allowed_roles:
            print(f"Access denied for user role: {self.user_role}")
            return None
        
        if self._real_database is None:
            self.connect()
        
        # Проверка для опасных операций
        if self._is_dangerous_query(sql) and self.user_role != "admin":
            print("Access denied: Only admin can execute dangerous queries")
            return None
        
        return self._real_database.query(sql)
    
    def _is_dangerous_query(self, sql: str) -> bool:
        dangerous_keywords = ["DROP", "DELETE", "TRUNCATE", "ALTER"]
        return any(keyword in sql.upper() for keyword in dangerous_keywords)

# Виртуальный прокси - отложенная загрузка
class VirtualDatabaseProxy(Database):
    def __init__(self):
        self._real_database = None
        self._is_connected = False
    
    def connect(self) -> bool:
        if self._real_database is None:
            print("VirtualProxy: Creating real database object...")
            self._real_database = RealDatabase()
        
        self._is_connected = self._real_database.connect()
        return self._is_connected
    
    def query(self, sql: str) -> Any:
        if not self._is_connected:
            print("VirtualProxy: Database not connected. Connecting first...")
            self.connect()
        
        return self._real_database.query(sql)

# Прокси с кэшированием
class CacheDatabaseProxy(Database):
    def __init__(self):
        self._real_database = None
        self._cache: Dict[str, Any] = {}
        self._is_connected = False
    
    def connect(self) -> bool:
        if self._real_database is None:
            self._real_database = RealDatabase()
        
        self._is_connected = self._real_database.connect()
        return self._is_connected
    
    def query(self, sql: str) -> Any:
        if not self._is_connected:
            self.connect()
        
        # Кэшируем только SELECT запросы
        if "SELECT" in sql.upper():
            if sql in self._cache:
                print(f"CacheProxy: Returning cached result for: {sql}")
                return self._cache[sql]
            
            result = self._real_database.query(sql)
            self._cache[sql] = result
            print("CacheProxy: Result cached")
            return result
        else:
            # Очищаем кэш при модификации данных
            if "INSERT" in sql.upper() or "UPDATE" in sql.upper() or "DELETE" in sql.upper():
                self._cache.clear()
                print("CacheProxy: Cache cleared due to data modification")
            
            return self._real_database.query(sql)

# Прокси с логированием
class LoggingDatabaseProxy(Database):
    def __init__(self):
        self._real_database = None
        self._is_connected = False
        self._log: List[str] = []
    
    def connect(self) -> bool:
        self._log.append(f"LOG: Attempting to connect at {time.strftime('%Y-%m-%d %H:%M:%S')}")
        
        if self._real_database is None:
            self._real_database = RealDatabase()
        
        self._is_connected = self._real_database.connect()
        
        self._log.append(f"LOG: Connection {'successful' if self._is_connected else 'failed'}")
        return self._is_connected
    
    def query(self, sql: str) -> Any:
        if not self._is_connected:
            self.connect()
        
        self._log.append(f"LOG: Executing query: {sql} at {time.strftime('%Y-%m-%d %H:%M:%S')}")
        
        start_time = time.time()
        result = self._real_database.query(sql)
        execution_time = time.time() - start_time
        
        self._log.append(f"LOG: Query executed in {execution_time:.2f} seconds")
        
        return result
    
    def get_log(self) -> List[str]:
        return self._log

if __name__ == "__main__":
    print("=== 1. Access Control Proxy ===")
    user_db = DatabaseProxy("user")
    admin_db = DatabaseProxy("admin")
    
    print("User trying to query:")
    user_db.query("SELECT * FROM users")
    
    print("\nAdmin trying to query:")
    admin_db.query("SELECT * FROM users")
    
    print("\n=== 2. Virtual Proxy ===")
    virtual_db = VirtualDatabaseProxy()
    virtual_db.query("SELECT * FROM products")
    
    print("\n=== 3. Cache Proxy ===")
    cache_db = CacheDatabaseProxy()
    cache_db.connect()
    
    cache_db.query("SELECT * FROM users")
    cache_db.query("SELECT * FROM users")
    cache_db.query("INSERT INTO users VALUES (1, 'John')")
    cache_db.query("SELECT * FROM users")
    
    print("\n=== 4. Logging Proxy ===")
    logging_db = LoggingDatabaseProxy()
    logging_db.query("SELECT * FROM logs")
    logging_db.query("UPDATE logs SET count = count + 1")
    
    print("Execution log:")
    for log_entry in logging_db.get_log():
        print(f"  {log_entry}")
