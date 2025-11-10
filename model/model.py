from database.museo_DAO import MuseoDAO
from database.artefatto_DAO import ArtefattoDAO

'''
    MODELLO: 
    - Rappresenta la struttura dati
    - Si occupa di gestire lo stato dell'applicazione
    - Si occupa di interrogare il DAO (chiama i metodi di MuseoDAO e ArtefattoDAO)
'''

class Model:
    def __init__(self):
        self._museo_dao = MuseoDAO()
        self._artefatto_dao = ArtefattoDAO()

    # --- ARTEFATTI ---
    def get_artefatti_filtrati(self, museo:str, epoca:str):
        """Restituisce la lista di tutti gli artefatti filtrati per museo e/o epoca (filtri opzionali)."""
        # TODO
        museo_id = None
        if museo is not None:
            museo_id = self._museo_dao.get_museo_id_by_name(museo)

        if museo_id is not None and epoca is not None:
            return self._artefatto_dao.get_artefatti_museo_epoca(museo_id, epoca)

        elif museo_id is not None and epoca is None:
            return self._artefatto_dao.get_artefatti_museo(museo_id)

        elif museo_id is None and epoca is not None:
            return self._artefatto_dao.get_artefatti_epoca(epoca)

        else:
            return self._artefatto_dao.get_all_artefatti()


    def get_epoche(self):
        """Restituisce la lista di tutte le epoche."""
        # TODO
        list_epoche = list(self._artefatto_dao.get_distinct_epoche())
        return list_epoche

    # --- MUSEI ---
    def get_musei(self):
        """ Restituisce la lista di tutti i musei."""
        # TODO
        list_musei = list(self._museo_dao.get_distinct_musei())
        return list_musei

