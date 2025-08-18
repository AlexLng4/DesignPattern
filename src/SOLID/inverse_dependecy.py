class MySQLDatabase:
    def connect(self):
        print("Connecting to MySQL database")

    def execute_query(self, query):
        print(f"Executing query: {query}")

class UserService:
    def __init__(self):
        # Directly depends on a concrete implementation
        self.db = MySQLDatabase()

    def get_user(self, user_id):
        self.db.connect()
        self.db.execute_query(f"SELECT * FROM users WHERE id = {user_id}")

# Usage
service = UserService()
service.get_user(42)



# good
from abc import ABC, abstractmethod

# Abstraction
class Database(ABC):
    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def execute_query(self, query: str):
        pass

# Low-level module 1
class MySQLDatabase(Database):
    def connect(self):
        print("Connecting to MySQL database")

    def execute_query(self, query):
        print(f"MySQL executing query: {query}")

# Low-level module 2 (could be a stub/mock or another DB)
class MockDatabase(Database):
    def connect(self):
        print("Mock connect")

    def execute_query(self, query):
        print(f"Mock executing query: {query}")

# High-level module
class UserService:
    def __init__(self, db: Database):
        self.db = db  # Dependency injection

    def get_user(self, user_id):
        self.db.connect()
        self.db.execute_query(f"SELECT * FROM users WHERE id = {user_id}")

# Usage with real DB
mysql_db = MySQLDatabase()
service = UserService(mysql_db)
service.get_user(42)

# Usage with mock DB (good for testing)
mock_db = MockDatabase()
mock_service = UserService(mock_db)
mock_service.get_user(99)