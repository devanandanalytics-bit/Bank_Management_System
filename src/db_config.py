import mysql.connector as myconn


def connect():
    return myconn.connect(
        host = "localhost",
        user = "root",
        password = "admin",
        database = "bank_system"
    )