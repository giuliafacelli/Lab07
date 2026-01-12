from database.DB_connect import ConnessioneDB
from model.artefattoDTO import Artefatto

"""
    ARTEFATTO DAO
    Gestisce le operazioni di accesso al database relative agli artefatti (Effettua le Query).
"""

class ArtefattoDAO:
    def __init__(self):
        pass

    # TODO

    @staticmethod
    def get_all_artefatti():
        conn = ConnessioneDB.get_connection()
        result = []

        if conn is not None:
            cursor = conn.cursor(dictionary=True)
            query = """
                    SELECT *
                    FROM artefatto
                    """
            cursor.execute(query)
            for row in cursor:
                artefatto = Artefatto(**row)
                result.append(artefatto)
            cursor.close()
            conn.close()
            return result
        else:
            print('Errore di connessione al database.')
            return None


    @staticmethod
    def get_artefatti_per_museo(museo: str, epoca: str):
        conn = ConnessioneDB.get_connection()
        result = []

        if conn is not None:
            cursor = conn.cursor(dictionary=True)
            query = """
                    SELECT a.*
                    FROM artefatto a, museo m
                    WHERE m.nome = COALESCE(%s, m.nome)
                    AND a.epoca = COALESCE(%s, a.epoca)
                    AND a.id_museo = m.id
                    """
            cursor.execute(query, (museo,epoca,))
            for row in cursor:
                artefatto = Artefatto(**row)
                result.append(artefatto)
            cursor.close()
            conn.close()
            return result
        else:
            print('Errore di connessione al database.')
            return None


    @staticmethod
    def get_artefatti_per_epoca(epoca):
        conn = ConnessioneDB.get_connection()
        result = []

        if conn is not None:
            cursor = conn.cursor(dictionary=True)
            query = """
                    SELECT *
                    FROM artefatto a, museo m
                    WHERE epoca = s%
                    """
            cursor.execute(query, (epoca,))
            for row in cursor:
                artefatto = Artefatto(**row)
                result.append(artefatto)
            cursor.close()
            conn.close()
            return result
        else:
            print('Errore di connessione al database.')
            return None


    @staticmethod
    def get_artefatti_museo_epoca(museo, epoca):
        conn = ConnessioneDB.get_connection()
        result = []

        if conn is not None:
            cursor = conn.cursor(dictionary=True)
            query = """
                    SELECT a.*
                    FROM artefatto a, museo m
                    WHERE a.id_museo = m.id
                    AND m.nome = %s
                    AND a.epoca = %s
                    """
            cursor.execute(query, (museo,epoca,))
            for row in cursor:
                artefatto = Artefatto(**row)
                result.append(artefatto)
            cursor.close()
            conn.close()
            return result
        else:
            print('Errore di connessione al database.')
            return None

    @staticmethod
    def get_epoche():
        conn = ConnessioneDB.get_connection()
        epoche = []

        if conn is not None:
            cursor = conn.cursor(dictionary=True)
            query = """
                    SELECT DISTINCT epoca
                    FROM artefatto a
                    """
            cursor.execute(query)
            for row in cursor:
                epoche.append(row['epoca'])
            cursor.close()
            conn.close()
            return epoche
        else:
            print('Errore di connessione al database.')
            return None





