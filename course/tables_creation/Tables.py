import psycopg2 as connector


connection = connector.connect(dbname= "course_db",
                               user= "postgres",
                               password= "rafael@dev",
                               host= "localhost",
                               port= "5432")
cursor = connection.cursor()


cursor.execute("""CREATE TABLE IF NOT EXISTS class(
                  classId INT PRIMARY KEY GENERATED ALWAYS AS IDENTITY,
                  name VARCHAR(45) NOT NULL,
                  shift VARCHAR(45) NOT NULL
                  );
                  """)

cursor.execute("""CREATE TABLE IF NOT EXISTS person(
                  personId INT PRIMARY KEY GENERATED ALWAYS AS IDENTITY,
                  document VARCHAR(11) NOT NULL,
                  name VARCHAR(50) NOT NULL,
                  age INT NOT NULL,
                  classId INT NOT NULL,
                  CONSTRAINT fk_classId FOREIGN KEY (classId) REFERENCES class(classId)
                  );
                  """)

cursor.execute("""CREATE TABLE IF NOT EXISTS address(
                  addressId INT PRIMARY KEY GENERATED ALWAYS AS IDENTITY,
                  street VARCHAR(100) NOT NULL,
                  number INT NOT NULL,
                  city VARCHAR(50) NOT NULL,
                  postcode VARCHAR(9),
                  neighborhood VARCHAR(100),
                  personId INT NOT NULL,
                  CONSTRAINT fk_personId FOREIGN KEY (personId) REFERENCES person(personId)
                  );
                  """)

connection.commit()

cursor.close()
connection.close()