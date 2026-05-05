import asyncio

import flet
from flet import ThemeMode, Text, TextField, OutlinedButton, Column, CrossAxisAlignment, Container, Colors, FontWeight, \
    View, FloatingActionButton, Icons, Button, ListView, Card, Row, Icon, ListTile, PopupMenuButton, PopupMenuItem, \
    Dropdown, DropdownOption


class Cinema:
    def __init__(self, nome, sala, preco, data, lugar):
        self.nome = nome
        self.sala = sala
        self.preco = preco
        self.data = data
        self.lugar = lugar


def main(page: flet.Page):
    # Configurações
    page.title = "Primeira APP"
    page.theme_mode = ThemeMode.DARK  # ou ThemeMode. Light
    page.window.width = 400
    page.window.height = 700

    lista_dados = []

    # Funções
    # Navegar
    def navegar(route):
        asyncio.create_task(
            page.push_route(route)
        )

    def montar_lista_padrao():
        list_view.controls.clear()

        for item in lista_dados:
            list_view.controls.append(
                ListTile(
                    leading=Icon(Icons.MOVIE_FILTER),
                    title=item.nome,
                    subtitle=item.data,
                    trailing=PopupMenuButton(
                        icon=Icons.MORE_VERT,
                        items=[
                            PopupMenuItem("Ver detalhes", icon=Icons.REMOVE_RED_EYE,
                                          on_click=lambda _, ingresso=item: ver_detalhes(ingresso)),
                            PopupMenuItem("Excluir", icon=Icons.DELETE, on_click=lambda: excluir(item)),
                        ]
                    ),

                )
            )

    def ver_detalhes(ingresso):
        text_nome.value = ingresso.nome
        text_sala.value = ingresso.sala
        text_preco.value = ingresso.preco
        text_data.value = ingresso.data
        text_lugar.value = ingresso.lugar

        navegar("/form-detalhes")

    def excluir(item):
        lista_dados.remove(item)
        montar_lista_padrao()

    def salvar_dados():
        nome = input_nome.value
        sala = input_sala.value
        preco = input_preco.value
        data = input_data.value
        lugar = input_lugar.value

        tem_erro = False
        if nome:
            input_nome.error = None
        else:
            tem_erro = True
            input_nome.error = "Campo obrigatorio"

        if sala:
            input_sala.error = None
        else:
            tem_erro = True
            input_sala.error = "Campo obrigatorio"

        if preco:
            input_preco.error = None
        else:
            tem_erro = True
            input_preco.error = "Campo obrigatorio"

        if data:
            input_data.error = None
        else:
            tem_erro = True
            input_data.error = "Campo obrigatorio"

        if lugar:
            input_lugar.error = None
        else:
            tem_erro = True
            input_lugar.error = "Campo obrigatorio"

        if not tem_erro:
            ingresso = Cinema(nome=nome, sala=sala, preco=preco, data=data, lugar=lugar)
            lista_dados.append(ingresso)
            input_nome.value = ""
            input_sala.value = ""
            input_preco.value = ""
            input_data.value = ""
            input_lugar.value = ""

            navegar(route="/lista_dados")
        montar_lista_padrao()

    # Gerenciar as telas(routes)
    def route_change():
        page.views.clear()
        page.views.append(
            View(
                controls=[
                    flet.AppBar(
                        title="Ingresso de cinema"
                    ),
                    list_view
                ],
                floating_action_button=FloatingActionButton(
                    icon=Icons.ADD,
                    on_click=lambda: navegar("/form_cadastro"),
                )
            )
        )

        if page.route == "/form_cadastro":
            page.views.append(
                View(
                    route="/form_cadastro",
                    controls=[
                        flet.AppBar(
                            title="Cadastro",
                        ),
                        input_nome,
                        input_sala,
                        input_preco,
                        input_data,
                        input_lugar,
                        btn_salvar,
                    ]
                )
            )

        elif page.route == "/form-detalhes":
            page.views.append(
                View(
                    route="/form-detalhes",
                    controls=[
                        flet.AppBar(
                            title="Detalhes",

                        ),
                        Container(
                            Column([

                                Row([
                                    Icon(Icons.MOVIE_FILTER, color=Colors.DEEP_PURPLE_200, size=20),
                                    text_nome,
                                ]),
                                Row([
                                    Icon(Icons.MEETING_ROOM, color=Colors.DEEP_PURPLE_200, size=20),
                                    text_sala,
                                ]),
                                Row([
                                    Icon(Icons.ATTACH_MONEY_ROUNDED, color=Colors.DEEP_PURPLE_200, size=20),
                                    text_preco,
                                ]),
                                Row([
                                    Icon(Icons.CALENDAR_MONTH, color=Colors.DEEP_PURPLE_200, size=20),
                                    text_data,
                                ]),
                                Row([
                                    Icon(Icons.CHAIR_ROUNDED, color=Colors.DEEP_PURPLE_200, size=20),
                                    text_lugar,
                                ]),

                            ],
                                horizontal_alignment=CrossAxisAlignment.CENTER,
                            ),
                            bgcolor=Colors.DEEP_PURPLE_500,
                            padding=15,
                            border_radius=10,
                            width=400,

                        )

                    ]
                )
            )

    # Voltar
    async def view_pop(e):
        if e.view is not None:
            page.views.remove(e.view)
            top_view = page.views[-1]
            await (page.push_route(top_view.route))

    # Componentes
    input_nome = TextField(label="Nome", hint_text="Digite o nome", on_submit=salvar_dados)
    input_sala = TextField(label="Sala", hint_text="Digite a sala", on_submit=salvar_dados)
    input_preco = TextField(label="Preço", hint_text="Digite o preço", on_submit=salvar_dados)
    input_data = TextField(label="Data", hint_text="Digite a data", on_submit=salvar_dados)
    input_lugar = TextField(label="Lugar", hint_text="Digite o lugar", on_submit=salvar_dados)

    text_nome = Text()
    text_sala = Text()
    text_preco = Text()
    text_data = Text()
    text_lugar = Text()

    btn_salvar = Button("Salvar", width=400, on_click=lambda: salvar_dados())

    list_view = ListView(height=500)

    # eventos
    page.on_route_change = route_change
    page.on_view_pop = view_pop

    route_change()


flet.run(main)
