import sqlite3 as connector
from Event import Event

connection = connector.connect("event_2.db")
cursor =  connection.cursor()

command = """SELECT * FROM events;"""
command_2 = """select * from events  join locations  on local_id = locations.id;"""

cursor.execute(command_2)

event_list = cursor.fetchall()
for event_register in event_list:
    event = Event(*event_register)
    print("event name: ", event.name, "Location: ", "date: ", event.date, "Local_id: ", event.local_id )

cursor.close()
connection.close()





