import psycopg2 as connector


connection = connector.connect(dbname= "course_db",
                               user= "postgres",
                               password= "rafael@dev",
                               host= "localhost",
                               port= "5432")

cursor = connection.cursor()

#classid 4, 5 and 6

command = """INSERT INTO person(document, name, age, classid)
               VALUES 
('12345678961', 'Kleber Torres', 27, 4),
('12345678962', 'Larissa Almeida', 23, 4),
('12345678963', 'Mauricio Rios', 28, 4),
('12345678964', 'Natalia Paiva', 25, 4),
('12345678965', 'Orlando Reis', 22, 4),
('12345678966', 'Priscila Costa', 31, 4),
('12345678967', 'Rafaela Rocha', 18, 4),
('12345678968', 'Samuel Araujo', 30, 4),
('12345678969', 'Tamara Sousa', 24, 4),
('12345678970', 'Ulisses Pinto', 26, 4),
('12345678971', 'Vera Queiroz', 20, 4),
('12345678972', 'Washington Luz', 28, 4),
('12345678973', 'Xuxa Oliveira', 19, 4),
('12345678974', 'Yago Santos', 27, 4),
('12345678975', 'Zilda Ramos', 29, 4),
('12345678976', 'Adriana Moreira', 21, 4),
('12345678977', 'Bruno Lima', 25, 4),
('12345678978', 'Cintia Castro', 22, 4),
('12345678979', 'Douglas Silva', 24, 4),
('12345678980', 'Elaine Borges', 30, 4),
('12345678981', 'Fabiana Alves', 18, 5),
('12345678982', 'Guilherme Rocha', 27, 5),
('12345678983', 'Heloisa Teixeira', 20, 5),
('12345678984', 'Israel Pires', 26, 5),
('12345678985', 'Janaina Braga', 32, 5),
('12345678986', 'Kevin Souza', 19, 5),
('12345678987', 'Larissa Lima', 23, 5),
('12345678988', 'Marcelo Torres', 21, 5),
('12345678989', 'Nicole Carvalho', 29, 5),
('12345678990', 'Otto Fernandes', 28, 5),
('12345678991', 'Patricia Melo', 20, 5),
('12345678992', 'Roberto Alves', 30, 5),
('12345678993', 'Sandra Gomes', 24, 5),
('12345678994', 'Thiago Rocha', 27, 5),
('12345678995', 'Ursula Moraes', 22, 5),
('12345678996', 'Vicente Lopes', 25, 5),
('12345678997', 'Wellington Freitas', 31, 5),
('12345678998', 'Xenia Azevedo', 18, 5),
('12345678999', 'Yasmin Rocha', 23, 5),
('12345679000', 'Zeca Nogueira', 26, 5);
"""

cursor.execute(command)

connection.commit()

cursor.close()
connection.close()