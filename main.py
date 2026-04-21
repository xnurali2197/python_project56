class DatabaseConnection:
    def __init__(self, host, username, password, database):
        self.host = host
        self.username = username
        self.password = password
        self.database = database
        self.connection = None

    def connect(self):
        import mysql.connector
        self.connection = mysql.connector.connect(
            host=self.host,
            user=self.username,
            password=self.password,
            database=self.database
        )

    def disconnect(self):
        if self.connection:
            self.connection.close()

    def execute_query(self, query):
        if self.connection:
            cursor = self.connection.cursor()
            cursor.execute(query)
            return cursor.fetchall()
        else:
            return None

    def insert_data(self, table, data):
        if self.connection:
            cursor = self.connection.cursor()
            cursor.execute(f"INSERT INTO {table} VALUES {data}")
            self.connection.commit()
            return cursor.lastrowid
        else:
            return None

    def update_data(self, table, data, condition):
        if self.connection:
            cursor = self.connection.cursor()
            cursor.execute(f"UPDATE {table} SET {data} WHERE {condition}")
            self.connection.commit()
            return cursor.rowcount
        else:
            return None

    def delete_data(self, table, condition):
        if self.connection:
            cursor = self.connection.cursor()
            cursor.execute(f"DELETE FROM {table} WHERE {condition}")
            self.connection.commit()
            return cursor.rowcount
        else:
            return None

class DatabaseHelper:
    def __init__(self, db_connection):
        self.db_connection = db_connection

    def get_all_data(self, table):
        query = f"SELECT * FROM {table}"
        return self.db_connection.execute_query(query)

    def get_data_by_id(self, table, id):
        query = f"SELECT * FROM {table} WHERE id = {id}"
        return self.db_connection.execute_query(query)

    def get_data_by_condition(self, table, condition):
        query = f"SELECT * FROM {table} WHERE {condition}"
        return self.db_connection.execute_query(query)

db_connection = DatabaseConnection("localhost", "root", "password", "mydatabase")
db_connection.connect()

db_helper = DatabaseHelper(db_connection)

data = db_helper.get_all_data("mytable")
print(data)

db_connection.disconnect()