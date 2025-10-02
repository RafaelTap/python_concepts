import psycopg2 as connector
from Person import Person


connection = connector.connect(dbname= "course_db",
                               user= "postgres",
                               password= "rafael@dev",
                               host= "localhost",
                               port= "5432")

cursor = connection.cursor()

# classid 2
person_21 = Person('12345678921', 'Ursula Castro', 20, 2)
person_22 = Person('12345678922', 'Victor Cardoso', 27, 2)
person_23 = Person('12345678923', 'Wagner Silva', 32, 2)
person_24 = Person('12345678924', 'Xavier Pinto', 24, 2)
person_25 = Person('12345678925', 'Yasmin Correia', 21, 2)
person_26 = Person('12345678926', 'Zeca Andrade', 29, 2)
person_27 = Person('12345678927', 'Alice Melo', 19, 2)
person_28 = Person('12345678928', 'Bernardo Brito', 23, 2)
person_29 = Person('12345678929', 'Clara Teixeira', 30, 2)
person_30 = Person('12345678930', 'Diego Rocha', 25, 2)
person_31 = Person('12345678931', 'Elaine Moraes', 28, 2)
person_32 = Person('12345678932', 'Fabio Pires', 20, 2)
person_33 = Person('12345678933', 'Giovana Farias', 22, 2)
person_34 = Person('12345678934', 'Hugo Tavares', 27, 2)
person_35 = Person('12345678935', 'Ingrid Cunha', 23, 2)
person_36 = Person('12345678936', 'Julio Prado', 26, 2)
person_37 = Person('12345678937', 'Kelly Lopes', 21, 2)
person_38 = Person('12345678938', 'Leonardo Batista', 19, 2)
person_39 = Person('12345678939', 'Monica Dias', 32, 2)
person_40 = Person('12345678940', 'Natanael Correia', 29, 2)

command = """INSERT INTO person (document, name, age, classid) VALUES (%s, %s, %s, %s)"""

cursor.execute(command, (person_21.document, person_21.name, person_21.age, person_21.classid))
cursor.execute(command, (person_22.document, person_22.name, person_22.age, person_22.classid))
cursor.execute(command, (person_23.document, person_23.name, person_23.age, person_23.classid))
cursor.execute(command, (person_24.document, person_24.name, person_24.age, person_24.classid))
cursor.execute(command, (person_25.document, person_25.name, person_25.age, person_25.classid))
cursor.execute(command, (person_26.document, person_26.name, person_26.age, person_26.classid))
cursor.execute(command, (person_27.document, person_27.name, person_27.age, person_27.classid))
cursor.execute(command, (person_28.document, person_28.name, person_28.age, person_28.classid))
cursor.execute(command, (person_29.document, person_29.name, person_29.age, person_29.classid))
cursor.execute(command, (person_30.document, person_30.name, person_30.age, person_30.classid))
cursor.execute(command, (person_31.document, person_31.name, person_31.age, person_31.classid))
cursor.execute(command, (person_32.document, person_32.name, person_32.age, person_32.classid))
cursor.execute(command, (person_33.document, person_33.name, person_33.age, person_33.classid))
cursor.execute(command, (person_34.document, person_34.name, person_34.age, person_34.classid))
cursor.execute(command, (person_35.document, person_35.name, person_35.age, person_35.classid))
cursor.execute(command, (person_36.document, person_36.name, person_36.age, person_36.classid))
cursor.execute(command, (person_37.document, person_37.name, person_37.age, person_37.classid))
cursor.execute(command, (person_38.document, person_38.name, person_38.age, person_38.classid))
cursor.execute(command, (person_39.document, person_39.name, person_39.age, person_39.classid))
cursor.execute(command, (person_40.document, person_40.name, person_40.age, person_40.classid))

connection.commit()

cursor.close()
connection.close()


