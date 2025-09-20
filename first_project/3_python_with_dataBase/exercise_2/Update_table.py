import sqlite3 as connector

connection = connector.connect("event_2.db")
connection.execute("PRAGMA foreign_keys = on")
cursor = connection.cursor()

command = "UPDATE participants SET email = 'rtw@email.com' WHERE name = 'rafael barros' "

cursor.execute(command)
connection.commit()

cursor.close()
connection.close()
