import flet as ft
from UI.view import View
from model.model import Model

'''
    CONTROLLER:
    - Funziona da intermediario tra MODELLO e VIEW
    - Gestisce la logica del flusso dell'applicazione
'''

class Controller:
    def __init__(self, view: View, model: Model):
        self._model = model
        self._view = view

        # Variabili per memorizzare le selezioni correnti
        self.museo_selezionato = None
        self.epoca_selezionata = None

    # POPOLA DROPDOWN
    # TODO

    def popola_dropdown_musei(self):
        list_musei = self._model.get_musei()

        option_musei_default = [ft.dropdown.Option(key = 'nessun filtro', text = 'Nessun filtro')]
        option_musei_nome = [ft.dropdown.Option(key = museo, text = museo) for museo in list_musei]

        option_musei = option_musei_default + option_musei_nome
        self._view._dd_museo.options = option_musei

        self._view._dd_museo.value = 'nessun filtro'
        self._view.update()

    def popola_dropdown_epoca(self):
        list_epoche = self._model.get_epoche()
        option_epoca_default = [ft.dropdown.Option(key = 'nessun filtro', text = 'Nessun filtro')]
        option_epoca_nome = [ft.dropdown.Option(key = epoca, text = epoca) for epoca in list_epoche]

        option_epoca = option_epoca_default + option_epoca_nome
        self._view._dd_epoca.options = option_epoca

        self._view._dd_epoca.value = 'nessun filtro'
        self._view.update()

    # CALLBACKS DROPDOWN
    # TODO
    def seleziona_museo(self, e):
        value = e.control.value
        if value is None or str(value).lower() == 'nessun filtro':
            self.museo_selezionato = None
        else:
            self.museo_selezionato = value

    def seleziona_epoca(self, e):
        value = e.control.value
        if value is None or str(value).lower() == 'nessun filtro':
            self.epoca_selezionata = None
        else:
            self.epoca_selezionata = value

    # AZIONE: MOSTRA ARTEFATTI
    # TODO

    def mostra_artefatti(self, e):
        museo = self.museo_selezionato
        epoca = self.epoca_selezionata

        self._view._list_results.controls.clear()

        try:
            artefatti = self._model.get_artefatti_filtrati(museo, epoca)
            if not artefatti:
                self._view.show_alert('Nessun artefatto corrisponde ai filtri selezionati.')
            else:
                for artefatto in artefatti:
                    self._view._list_results.controls.append(
                        ft.Text(f"Nome: {artefatto.nome} | Epoca: {artefatto.epoca} | Tipologia: {artefatto.tipologia}")
                    )
                    self._view._list_results.controls.append(ft.Container(height=10))
        except Exception as ex:
            self._view.show_alert(ex)

        self._view.update()


