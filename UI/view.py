import flet as ft
from UI.alert import AlertManager


class View:
    def __init__(self, page: ft.Page):
        self._page = page
        self._page.title = "Interazioni tra geni"
        self._page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self._page.theme_mode = ft.ThemeMode.DARK
        self._alert = AlertManager(page)
        self._controller = None
        self._lst_result = None
        self._txtGeneId = None

    def load_interface(self):
        self._page.controls.append(
            ft.Text("Interazioni tra geni", color="teal", size=24)
        )

        self._btnCreateGraph = ft.Button(
            "Crea grafo",
            on_click=self._controller.handleCreateGraph,
            bgcolor="teal",
            color="white",
            width=180,
        )
        self._txtGeneId = ft.TextField(label="ID gene", width=170, border_color="teal")
        self._txtSoglia = ft.TextField(label="Soglia S", width=120, border_color="teal")
        self._btnRicercaCammino = ft.Button(
            "Ricerca cammino",
            on_click=self._controller.handleRicercaCammino,
            bgcolor="teal",
            color="white",
            width=210,
        )
        self._page.controls.append(
            ft.Row([self._btnCreateGraph], alignment=ft.MainAxisAlignment.CENTER)
        )
        self._page.controls.append(
            ft.Row(
                [self._txtGeneId, self._txtSoglia, self._btnRicercaCammino],
                alignment=ft.MainAxisAlignment.CENTER,
                wrap=True,
            )
        )
        self._lst_result = ft.ListView(expand=1, spacing=10, padding=20, auto_scroll=False)
        self._page.controls.append(self._lst_result)
        self.update_page()

    def set_controller(self, controller):
        self._controller = controller

    def update_page(self):
        self._page.update()

    def alert(self, msg):
        self._alert.show_alert(msg)
