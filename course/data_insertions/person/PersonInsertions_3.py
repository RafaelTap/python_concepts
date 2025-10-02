import psycopg2 as connector
from Person import Person

connection = connector.connect(dbname= "course_db",
                               user= "postgres",
                               password= "rafael@dev",
                               host= "localhost",
                               port= "5432")

cursor = connection.cursor()

# classid 3
person_41 = Person('12345678941', 'Otavio Paiva', 24, 3)
person_42 = Person('12345678942', 'Patricia Simões', 28, 3)
person_43 = Person('12345678943', 'Ricardo Moreira', 31, 3)
person_44 = Person('12345678944', 'Simone Braga', 22, 3)
person_45 = Person('12345678945', 'Tatiana Leal', 20, 3)
person_46 = Person('12345678946', 'Ubirajara Castro', 30, 3)
person_47 = Person('12345678947', 'Vanessa Moura', 27, 3)
person_48 = Person('12345678948', 'William Campos', 25, 3)
person_49 = Person('12345678949', 'Ximena Lopes', 18, 3)
person_50 = Person('12345678950', 'Yuri Peixoto', 21, 3)
person_51 = Person('12345678951', 'Amanda Duarte', 22, 3)
person_52 = Person('12345678952', 'Brenda Correia', 23, 3)
person_53 = Person('12345678953', 'Caio Vieira', 19, 3)
person_54 = Person('12345678954', 'Diana Barros', 28, 3)
person_55 = Person('12345678955', 'Eduardo Mendes', 26, 3)
person_56 = Person('12345678956', 'Fernanda Alves', 24, 3)
person_57 = Person('12345678957', 'Gustavo Moreira', 32, 3)
person_58 = Person('12345678958', 'Helena Nogueira', 21, 3)
person_59 = Person('12345678959', 'Igor Vasconcelos', 29, 3)
person_60 = Person('12345678960', 'Joana Silveira', 20, 3)

command = """INSERT INTO person(document, name, age, classid) VALUES (%(document)s, %(name)s, %(age)s, %(classid)s)"""

cursor.execute(command, {"document":person_41.document,
                        "name":person_41.name,
                        "age":person_41.age,
                        "classid":person_41.classid})

cursor.execute(command, {"document":person_42.document,
                        "name":person_42.name,
                        "age":person_42.age,
                        "classid":person_42.classid})

cursor.execute(command, {"document":person_43.document,
                        "name":person_43.name,
                        "age":person_43.age,
                        "classid":person_43.classid})

cursor.execute(command, {"document":person_44.document,
                        "name":person_44.name,
                        "age":person_44.age,
                        "classid":person_44.classid})

cursor.execute(command, {"document":person_45.document,
                        "name":person_45.name,
                        "age":person_45.age,
                        "classid":person_45.classid})

cursor.execute(command, {"document":person_46.document,
                        "name":person_46.name,
                        "age":person_46.age,
                        "classid":person_46.classid})

cursor.execute(command, {"document":person_47.document,
                        "name":person_47.name,
                        "age":person_47.age,
                        "classid":person_47.classid})

cursor.execute(command, {"document":person_48.document,
                        "name":person_48.name,
                        "age":person_48.age,
                        "classid":person_48.classid})

cursor.execute(command, {"document":person_49.document,
                        "name":person_49.name,
                        "age":person_49.age,
                        "classid":person_49.classid})

cursor.execute(command, {"document":person_50.document,
                        "name":person_50.name,
                        "age":person_50.age,
                        "classid":person_50.classid})

cursor.execute(command, {"document":person_51.document,
                        "name":person_51.name,
                        "age":person_51.age,
                        "classid":person_51.classid})

cursor.execute(command, {"document":person_52.document,
                        "name":person_52.name,
                        "age":person_52.age,
                        "classid":person_52.classid})

cursor.execute(command, {"document":person_53.document,
                        "name":person_53.name,
                        "age":person_53.age,
                        "classid":person_53.classid})

cursor.execute(command, {"document":person_54.document,
                        "name":person_54.name,
                        "age":person_54.age,
                        "classid":person_54.classid})

cursor.execute(command, {"document":person_55.document,
                        "name":person_55.name,
                        "age":person_55.age,
                        "classid":person_55.classid})

cursor.execute(command, {"document":person_56.document,
                        "name":person_56.name,
                        "age":person_56.age,
                        "classid":person_56.classid})

cursor.execute(command, {"document":person_57.document,
                        "name":person_57.name,
                        "age":person_57.age,
                        "classid":person_57.classid})

cursor.execute(command, {"document":person_58.document,
                        "name":person_58.name,
                        "age":person_58.age,
                        "classid":person_58.classid})

cursor.execute(command, {"document":person_59.document,
                        "name":person_59.name,
                        "age":person_59.age,
                        "classid":person_59.classid})

cursor.execute(command, {"document":person_60.document,
                        "name":person_60.name,
                        "age":person_60.age,
                        "classid":person_60.classid})




connection.commit()

cursor.close()
connection.close()