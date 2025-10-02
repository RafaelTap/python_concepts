import psycopg2 as connector

connection = connector.connect(dbname= "course_db",
                               user= "postgres",
                               password= "rafael@dev",
                               host= "Localhost",
                               port= "5432")

cursor = connection.cursor()

data = [
    {"document": "12345679001", "name": "Arthur Ribeiro", "age": 19, "classid": 6},
    {"document": "12345679002", "name": "Bia Vasques", "age": 22, "classid": 6},
    {"document": "12345679003", "name": "Caue Andrade", "age": 28, "classid": 6},
    {"document": "12345679004", "name": "Debora Martins", "age": 21, "classid": 6},
    {"document": "12345679005", "name": "Emerson Vieira", "age": 29, "classid": 6},
    {"document": "12345679006", "name": "Flavia Souza", "age": 23, "classid": 6},
    {"document": "12345679007", "name": "Gabriel Duarte", "age": 27, "classid": 6},
    {"document": "12345679008", "name": "Helio Ferreira", "age": 25, "classid": 6},
    {"document": "12345679009", "name": "Iris Matos", "age": 20, "classid": 6},
    {"document": "12345679010", "name": "Joao Pedro", "age": 24, "classid": 6},
    {"document": "12345679011", "name": "Katia Mendes", "age": 26, "classid": 6},
    {"document": "12345679012", "name": "Leandro Gomes", "age": 30, "classid": 6},
    {"document": "12345679013", "name": "Marta Reis", "age": 18, "classid": 6},
    {"document": "12345679014", "name": "Nelson Pires", "age": 32, "classid": 6},
    {"document": "12345679015", "name": "Olga Silva", "age": 19, "classid": 6},
    {"document": "12345679016", "name": "Pedro Henrique", "age": 28, "classid": 6},
    {"document": "12345679017", "name": "Quenia Falcão", "age": 25, "classid": 6},
    {"document": "12345679018", "name": "Renato Lima", "age": 29, "classid": 6},
    {"document": "12345679019", "name": "Silvia Braga", "age": 22, "classid": 6},
    {"document": "12345679020", "name": "Tomas Duarte", "age": 27, "classid": 6}
        ]

command = """INSERT INTO person(document, name, age, classid) VALUES(%(document)s, %(name)s, %(age)s, %(classid)s)"""

cursor.executemany(command, data)

connection.commit()

cursor.close()
connection.close()