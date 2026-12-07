import mysql.connector

def conexao(host,user, password, port, database):
    try:
        return mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            port=port,
            database=database,
        )
    except mysql.connector.Error as err:
        print(err)

