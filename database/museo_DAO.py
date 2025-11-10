from database.DB_connect import ConnessioneDB
from model.museoDTO import Museo

"""
    Museo DAO
    Gestisce le operazioni di accesso al database relative ai musei (Effettua le Query).
"""

class MuseoDAO:
    def __init__(self):
        pass

    def get_museo_id_by_name(self, nome_museo: str) -> int | None:
        conn = ConnessioneDB.get_connection()
        if conn is None: return None

        museo_id = None
        cursor = None
        try:
            query = 'SELECT id FROM museo WHERE nome = %s'
            cursor = conn.cursor()
            cursor.execute(query, (nome_museo,))
            result = cursor.fetchone()
            if result:
                museo_id = result[0]
        except Exception as e:
            print(f"Errore nel get_museo_id_by_name: {e}")
        finally:
            if cursor: cursor.close()
            if conn and conn.is_connected(): conn.close()

        return museo_id


    def _execute_query(self, query: str, params: tuple = None) -> list[Museo]:
        conn = ConnessioneDB.get_connection()
        if conn is None:
            return []

        cursor = None
        rows = []
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute(query, params or ())

            rows = cursor.fetchall()

        except Exception as e:
            print(f'Errore query in MuseoDAO: {e}')

        finally:
            if cursor:
                cursor.close()
            if conn and conn.is_connected():
                conn.close()

        list_musei = []
        for row in rows:  # o for row in cursor
            list_musei.append(Museo(
                id=row.get('id'),
                nome=row.get('nome'),
                tipologia=row.get('tipologia')
            ))
        return list_musei

    def get_all_musei(self) -> list[Museo]:
        query = 'SELECT * FROM museo'
        return self._execute_query(query)

    def get_distinct_musei(self) -> list[Museo]:
        conn = ConnessioneDB.get_connection()
        if conn is None: return []

        nomi = []
        cursor = None
        try:
            query = 'SELECT DISTINCT nome FROM museo ORDER BY nome'
            cursor = conn.cursor()  # NON dictionary=True per singola colonna
            cursor.execute(query)
            nomi = [row[0] for row in cursor.fetchall()]
        except Exception as e:
            print(f"Errore nel get_distinct_nomi_musei: {e}")
        finally:
            if cursor: cursor.close()
            if conn and conn.is_connected(): conn.close()

        return nomi

