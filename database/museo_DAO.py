from database.DB_connect import ConnessioneDB
from model.museoDTO import Museo

"""
    Museo DAO
    Gestisce le operazioni di accesso al database relative ai musei (Effettua le Query).
"""

class MuseoDAO:
    def __init__(self):
        pass

    @staticmethod
    def get_all_musei():
        conn = ConnessioneDB.get_connection()
        result = []

        if conn is not None:
            cursor = conn.cursor(dictionary=True)
            query = """
                    SELECT *
                    FROM museo
                    """
            cursor.execute(query)
            for row in cursor:
                museo = Museo(**row)
                result.append(museo)
            cursor.close()
            conn.close()
            return result
        else:
            print('Errore di connessione al database.')
            return None
