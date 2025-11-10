import flet as ft
from UI.alert import AlertManager

'''
    VIEW:
    - Rappresenta l'interfaccia utente
    - Riceve i dati dal MODELLO e li presenta senza modificarli
'''

class View:
    def __init__(self, page: ft.Page):
        # Page
        self.page = page
        self.page.title = "Lab07"
        self.page.horizontal_alignment = "center"
        self.page.theme_mode = ft.ThemeMode.DARK

        # Alert
        self.alert = AlertManager(page)

        # Controller
        self.controller = None

    def show_alert(self, messaggio):
        self.alert.show_alert(messaggio)

    def set_controller(self, controller):
        self.controller = controller

    def update(self):
        self.page.update()

    def load_interface(self):
        """ Crea e aggiunge gli elementi di UI alla pagina e la aggiorna. """
        # --- Sezione 1: Intestazione ---
        self.txt_titolo = ft.Text(value="Musei di Torino", size=38, weight=ft.FontWeight.BOLD)

        # --- Sezione 2: Filtraggio ---
        # TODO
        self._dd_museo = ft.Dropdown(label = 'Museo',
                                     width = 500,
                                     hint_text = 'Selezionare un museo',
                                     options = [],
                                     on_change = self.controller.seleziona_museo
                                     )
        self._dd_epoca = ft.Dropdown(label = 'Epoca',
                                     width = 500,
                                     hint_text = "Selezionare un'epoca",
                                     options = [],
                                     on_change = self.controller.seleziona_epoca
                                     )


        # Sezione 3: Artefatti
        # TODO

        self._mostra_artefatti = ft.ElevatedButton(text='Mostra Artefatti',
                                                   width=200,
                                                   on_click=self.controller.mostra_artefatti)
        self._list_results = ft.ListView(spacing=20, expand=1)


        # --- Toggle Tema ---
        self.toggle_cambia_tema = ft.Switch(label="Tema scuro", value=True, on_change=self.cambia_tema)

        # --- Layout della pagina ---
        self.page.add(
            self.toggle_cambia_tema,

            # Sezione 1
            self.txt_titolo,
            ft.Divider(),

            # Sezione 2: Filtraggio
            # TODO

            ft.Row([self._dd_museo, self._dd_epoca], alignment = 'CENTER'),
            ft.Divider(),

            # Sezione 3: Artefatti
            # TODO

            ft.Row([self._mostra_artefatti], alignment = 'CENTER'),
            ft.Container(content=self._list_results, expand=True)
        )

        self.page.scroll = "adaptive"
        self.controller.popola_dropdown_musei()
        self.controller.popola_dropdown_epoca()
        self.page.update()

    def cambia_tema(self):
        """ Cambia tema scuro/chiaro """
        self.page.theme_mode = ft.ThemeMode.DARK if self.toggle_cambia_tema.value else ft.ThemeMode.LIGHT
        self.toggle_cambia_tema.label = "Tema scuro" if self.toggle_cambia_tema.value else "Tema chiaro"
        self.page.update()
