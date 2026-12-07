import mysql
import conexao as cnn
import config as c

def entrada_veiculos(placa, modelo, cor, horario_entrada):
    try:
        conn = cnn.conexao("localhost", "root", "123456", 3306, "db_smartpark")
        cursor = conn.cursor()
        sql = "INSERT INTO veiculos (placa, modelo, cor, horario_entrada) values (%s, %s, %s, %s)"
        cursor.execute(sql, (placa, modelo, cor, horario_entrada))
        conn.commit()
        cursor.execute("SELECT COUNT(*) FROM veiculos")

        c.quantidade_carros = cursor.fetchone()[0]
        print ("Veículo cadastrado com sucesso!")
    except mysql.connector.Error as err:
        print(err)
    finally:
        cursor.close()

def contar_veiculos_estacionados():
    conn = cnn.conexao("localhost", "root", "123456", 3306, "db_smartpark")
    cursor = conn.cursor()

    sql = "SELECT COUNT(*) FROM veiculos WHERE horario_saida IS NULL"
    cursor.execute(sql)

    quantidade = cursor.fetchone()[0]

    cursor.close()
    conn.close()

    return quantidade

def mostrar_veiculos():
    try:
        conn = cnn.conexao("localhost", "root", "123456", 3306, "db_smartpark")
        cursor = conn.cursor()
        sql = "select id_veiculo, placa, modelo from veiculos where horario_saida is null"
        cursor.execute(sql)
        veiculos = cursor.fetchall()
        for veiculo in veiculos:
            print(veiculo)
    except Exception as e:
        print(e)

def saida_veiculos(horario_saida, placa):
    try:
        conn = cnn.conexao("localhost", "root", "123456", 3306, "db_smartpark")
        cursor = conn.cursor()

        sql = "UPDATE veiculos SET horario_saida = %s WHERE placa = %s"
        cursor.execute(sql, (horario_saida, placa))
        conn.commit()
        print("Saída realizada com sucesso!")

    except mysql.connector.Error as err:
        print(err)
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None:
            conn.close()

def buscar_veiculos(placa):
    conn = None
    cursor = None

    try:
        conn = cnn.conexao("localhost", "root", "123456", 3306, "db_smartpark")
        cursor = conn.cursor(dictionary=True)

        sql = """
        SELECT * FROM veiculos
        WHERE placa = %s AND horario_saida IS NULL
        """

        cursor.execute(sql, (placa,))
        veiculo = cursor.fetchone()

        return veiculo

    except mysql.connector.Error as err:
        print(err)
        return None

    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None:
            conn.close()