import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="sivas200424mcr104",
        database="ats_app"
    )
