import psycopg2 as connector
from Class import Class


connection = connector.connect(dbname= "course_db",
                               user= "postgres",
                               password= "rafael@dev",
                               host= "localhost",
                               port= "5432")

cursor = connection.cursor()

class_1 = Class("EFOM", "morning")
class_2 = Class("EEAR", "morning")
class_3 = Class("ESA", "morning")
class_4 = Class("ITA", "night")
class_5 = Class("IME", "night")
class_6  = Class("AMAN", "night")

command = """INSERT INTO class(name, shift) VALUES(%(name)s, %(shift)s)"""

cursor.execute(command, ({"name": class_1.name,
                          "shift": class_1.shift}))

cursor.execute(command, ({"name": class_2.name,
                          "shift": class_2.shift}))

cursor.execute(command, ({"name": class_3.name,
                          "shift": class_3.shift}))

cursor.execute(command, ({"name": class_4.name,
                          "shift": class_4.shift}))

cursor.execute(command, ({"name": class_5.name,
                          "shift": class_5.shift}))

cursor.execute(command, ({"name": class_6.name,
                          "shift": class_6.shift}))

connection.commit()

cursor.close()
connection.close()
