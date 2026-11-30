# Implement a Database class that ensures only one instance of itself can ever exist. If a user tries to create a second instance, it should return the first one created.

class Database:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            print("Database instance created.")
        return cls._instance


db1 = Database()
db2 = Database()

print("DB1:", db1)
print("DB2:", db2)

print("Are both instances same?", db1 is db2)
