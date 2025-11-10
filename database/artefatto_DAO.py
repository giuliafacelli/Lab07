from database.DB_connect import ConnessioneDB
from model.artefattoDTO import Artefatto

"""
    ARTEFATTO DAO
    Gestisce le operazioni di accesso al database relative agli artefatti (Effettua le Query).
"""

class ArtefattoDAO:
    def __init__(self):
        pass

    def _execute_query(self, query: str, params: tuple = None) -> list[Artefatto]:
        conn = ConnessioneDB.get_connection()
        if conn is None:
            print('Connection error')
            return []

        cursor = None
        rows = []
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute(query, params or ())

            rows = cursor.fetchall()

        except Exception as e:
            print(f'Errore query in ArtefattoDAO: {e}')

        finally:
            if cursor:
                cursor.close()
                # ✅ CORREZIONE: Chiudi la connessione (la rilascia al pool)
            if conn and conn.is_connected():
                conn.close()


        list_artefatti = []
        for row in rows:
            list_artefatti.append(Artefatto(
                id=row.get('id'),
                nome=row.get('nome'),
                tipologia=row.get('tipologia'),
                epoca=row.get('epoca'),
                id_museo=row.get('id_museo')
            ))
        return list_artefatti


    def get_all_artefatti(self) -> list[Artefatto]:      # Visualizzare gli artefatti presenti in tutti i musei
        query = 'SELECT * FROM artefatto'
        return self._execute_query(query)

    def get_artefatti_museo(self, museo_id: int) -> list[Artefatto]: # Visualizzare gli artefatti di uno specifico museo
        query = 'SELECT * FROM artefatto WHERE id_museo = %s'
        return self._execute_query(query, (museo_id,))

    def get_artefatti_epoca(self, epoca: str) -> list[Artefatto]:
        query = 'SELECT * FROM artefatto WHERE epoca = %s'
        return self._execute_query(query, (epoca,))

    def get_artefatti_museo_epoca(self, museo_id: int, epoca: str) -> list[Artefatto]:
        query = 'SELECT * FROM artefatto WHERE id_museo = %s AND epoca = %s'
        return self._execute_query(query, (museo_id, epoca))

    def get_distinct_epoche(self) -> list[str]:  # ⬅️ Il tipo di ritorno corretto è list[str]
        conn = ConnessioneDB.get_connection()
        if conn is None: return []

        epoche = []
        cursor = None
        try:
            query = 'SELECT DISTINCT epoca FROM artefatto WHERE epoca IS NOT NULL ORDER BY epoca'

            cursor = conn.cursor()
            cursor.execute(query)

            epoche = [row[0] for row in cursor.fetchall()]

        except Exception as e:
            print(f"Errore nel get_distinct_epoche: {e}")
        finally:
            if cursor: cursor.close()
            if conn and conn.is_connected(): conn.close()

        return epoche



