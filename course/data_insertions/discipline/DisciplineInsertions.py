import psycopg2 as connector


try:
    connection = connector.connect(dbname="course_db",
                                   user="postgres",
                                   password="rafael@dev",
                                   host="localhost",
                                   port="5432")
    cursor = connection.cursor()

    data = [{'grade': 8.2, 'personid': 1},
            {'grade': 8.0, 'personid': 2},
            {'grade': 9, 'personid': 3},
            {'grade': 9.3, 'personid': 4},
            {'grade': 7.8, 'personid': 5},
            {'grade': 7.2, 'personid': 6},
            {'grade': 7.0, 'personid': 7},
            {'grade': 10, 'personid': 8},
            {'grade': 6.8, 'personid': 9},
            {'grade': 7.0, 'personid': 10},
            {'grade': 7.9, 'personid': 11},
            {'grade': 9, 'personid': 12},
            {'grade': 9.2, 'personid': 13},
            {'grade': 9.2, 'personid': 14},
            {'grade': 6.6, 'personid': 15},
            {'grade': 9.1, 'personid': 16},
            {'grade': 9.5, 'personid': 17},
            {'grade': 5.0, 'personid': 18},
            {'grade': 8.4, 'personid': 19},
            {'grade': 10, 'personid': 20}]


    command = """INSERT INTO mathematics(grade, personid) 
             VALUES
             (%(grade)s, %(personid)s)
             """

    cursor.executemany(command, data)
    connection.commit()

except Exception as error:
    print(error)
finally:
    cursor.close()
    connection.close()
