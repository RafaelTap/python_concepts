import psycopg2 as connector
from Person import Person


connection = connector.connect(dbname= "course_db",
                               user= "postgres",
                               password= "rafael@dev",
                               host= "localhost",
                               port= "5432")

cursor = connection.cursor()

#classid 1
person_1 = Person('12345678901', 'Ana Silva', 21, 1)
person_2 = Person('12345678902', 'Bruno Souza', 23, 1)
person_3 = Person('12345678903', 'Carla Mendes', 19, 1)
person_4 = Person('12345678904', 'Daniel Oliveira', 25, 1)
person_5 = Person('12345678905', 'Eduarda Lima', 22, 1)
person_6 = Person('12345678906', 'Felipe Martins', 28, 1)
person_7 = Person('12345678907', 'Gabriela Rocha', 20, 1)
person_8 = Person('12345678908', 'Henrique Alves', 26, 1)
person_9 = Person('12345678909', 'Isabela Costa', 24, 1)
person_10 = Person('12345678910', 'João Pereira', 27, 1)
person_11 = Person('12345678911', 'Karina Duarte', 29, 1)
person_12 = Person('12345678912', 'Lucas Fernandes', 18, 1)
person_13 = Person('12345678913', 'Mariana Gomes', 23, 1)
person_14 = Person('12345678914', 'Nicolas Freitas', 30, 1)
person_15 = Person('12345678915', 'Olivia Ribeiro', 22, 1)
person_16 = Person('12345678916', 'Paulo Azevedo', 31, 1)
person_17 = Person('12345678917', 'Queila Barros', 19, 1)
person_18 = Person('12345678918', 'Rafael Torres', 25, 1)
person_19 = Person('12345678919', 'Sabrina Monteiro', 28, 1)
person_20 = Person('12345678920', 'Thiago Nunes', 26, 1)

command = """INSERT INTO person(document, name, age, classid) VALUES(%(document)s, %(name)s, %(age)s, %(classid)s)"""

cursor.execute(command, {"document":person_1.document,
                        "name":person_1.name,
                        "age":person_1.age,
                        "classid":person_1.classid})

cursor.execute(command, {"document":person_2.document,
                        "name":person_2.name,
                        "age":person_2.age,
                        "classid":person_2.classid})

cursor.execute(command, {"document":person_3.document,
                        "name":person_3.name,
                        "age":person_3.age,
                        "classid":person_3.classid})

cursor.execute(command, {"document":person_4.document,
                        "name":person_4.name,
                        "age":person_4.age,
                        "classid":person_4.classid})

cursor.execute(command, {"document":person_5.document,
                        "name":person_5.name,
                        "age":person_5.age,
                        "classid":person_5.classid})

cursor.execute(command, {"document":person_6.document,
                        "name":person_6.name,
                        "age":person_6.age,
                        "classid":person_6.classid})

cursor.execute(command, {"document":person_7.document,
                        "name":person_7.name,
                        "age":person_7.age,
                        "classid":person_7.classid})

cursor.execute(command, {"document":person_8.document,
                        "name":person_8.name,
                        "age":person_8.age,
                        "classid":person_8.classid})

cursor.execute(command, {"document":person_9.document,
                        "name":person_9.name,
                        "age":person_9.age,
                        "classid":person_9.classid})

cursor.execute(command, {"document":person_10.document,
                        "name":person_10.name,
                        "age":person_10.age,
                        "classid":person_10.classid})

cursor.execute(command, {"document":person_11.document,
                        "name":person_11.name,
                        "age":person_11.age,
                        "classid":person_11.classid})

cursor.execute(command, {"document":person_12.document,
                        "name":person_12.name,
                        "age":person_12.age,
                        "classid":person_12.classid})

cursor.execute(command, {"document":person_13.document,
                        "name":person_13.name,
                        "age":person_13.age,
                        "classid":person_13.classid})

cursor.execute(command, {"document":person_14.document,
                        "name":person_14.name,
                        "age":person_14.age,
                        "classid":person_14.classid})

cursor.execute(command, {"document":person_15.document,
                        "name":person_15.name,
                        "age":person_15.age,
                        "classid":person_15.classid})

cursor.execute(command, {"document":person_16.document,
                        "name":person_16.name,
                        "age":person_16.age,
                        "classid":person_16.classid})

cursor.execute(command, {"document":person_17.document,
                        "name":person_17.name,
                        "age":person_17.age,
                        "classid":person_17.classid})

cursor.execute(command, {"document":person_18.document,
                        "name":person_18.name,
                        "age":person_18.age,
                        "classid":person_18.classid})

cursor.execute(command, {"document":person_19.document,
                        "name":person_19.name,
                        "age":person_19.age,
                        "classid":person_19.classid})

cursor.execute(command, {"document":person_20.document,
                        "name":person_20.name,
                        "age":person_20.age,
                        "classid":person_20.classid})

connection.commit()

cursor.close()
connection.close()


