import sqlite3 as connector
from Participant import Participant

connection = connector.connect("event_2.db")
cursor = connection.cursor()

command = """SELECT * FROM participants"""
command_1 = """SELECT name FROM participants WHERE event_id = 2 """

cursor.execute(command)

p_list = cursor.fetchall()
print("register type from fetchall: ", type(p_list))

for participants_list in p_list:
    participant = Participant(*participants_list)
    print("name: ", participant.name, "-->>", type(participant.name))
    print("e-mail: ", participant.email, "-->>", type(participant.email))

cursor.close()
connection.close()