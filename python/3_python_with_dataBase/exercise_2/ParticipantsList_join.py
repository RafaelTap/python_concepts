import sqlite3 as connector
from Participant import Participant

connection = connector.connect("event_2.db")
cursor = connection.cursor()

command = """select participants.name, participants.email, events.name
from participants join events on participants.event_id = events.id;"""

participants_register = cursor.fetchall()
for participant_register in participants_register:
    participant = Participant(*participant_register)
    print("participant name: ", participant.name, "event name: ", participant.event_id )

cursor.close()
connection.close()