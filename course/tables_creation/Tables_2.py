import psycopg2 as connector

connection = connector.connect(dbname= "course_db",
                               user= "postgres",
                               password= "rafael@dev",
                               host= "localhost",
                               port= "5432"
                               )

cursor = connection.cursor()

cursor.execute( """CREATE TABLE IF NOT EXISTS mathematics(
             mathId DECIMAL PRIMARY KEY GENERATED ALWAYS AS IDENTITY,
             grade int NOT NULL,
             personid INT NOT NULL,
             CONSTRAINT fk_personid FOREIGN KEY (personid) REFERENCES person(personid));
             """)

cursor.execute( """CREATE TABLE IF NOT EXISTS portuguese(
             portugueseId DECIMAL PRIMARY KEY GENERATED ALWAYS AS IDENTITY,
             grade int NOT NULL,
             personid INT NOT NULL,
             CONSTRAINT fk_personid FOREIGN KEY (personid) REFERENCES person(personid));
             """)

cursor.execute( """CREATE TABLE IF NOT EXISTS geograph(
             geographId DECIMAL PRIMARY KEY GENERATED ALWAYS AS IDENTITY,
             grade int NOT NULL,
             personid INT NOT NULL,
             CONSTRAINT fk_personid FOREIGN KEY (personid) REFERENCES person(personid));
             """)

cursor.execute( """CREATE TABLE IF NOT EXISTS history(
             historyId DECIMAL PRIMARY KEY GENERATED ALWAYS AS IDENTITY,
             grade int NOT NULL,
             personid INT NOT NULL,
             CONSTRAINT fk_personid FOREIGN KEY (personid) REFERENCES person(personid));
             """)

connection.commit()

cursor.close()
connection.close()
