import asyncio

import flet
from flet import ThemeMode, View, Colors, Button, TextField, OutlinedButton, Text, Container, Row, Icon, Icons, Column, CrossAxisAlignment


def main(page: flet.Page):
    # Configurações

    page.title = "Exemplo de Navegação"
    page.theme_mode = ThemeMode.DARK
    page.window.width = 400
    page.window.height = 700

    # Funções

    def ingresso():
        text.value = f"Nome do filme: {input_nome.value}"
        text_sala.value = f"Sala: {input_sala.value}"
        text_preco.value = f"Preço: R$ {input_preco.value}"
        text_data.value = f"Data: {input_data.value} "
        text_lugar.value = f"Lugar: {input_lugar.value} "

        tem_erro = False
        if input_nome.value:
            input_nome.error = None
        else:
            tem_erro = True
            input_nome.error = "Campo obrigatorio"

        if input_sala.value:
            input_sala.error = None
        else:
            tem_erro = True
            input_sala.error = "Campo obrigatorio"

        if input_preco.value:
            input_preco.error = None
        else:
            tem_erro = True
            input_preco.error = "Campo obrigatorio"

        if input_data.value:
            input_data.error = None
        else:
            tem_erro = True
            input_data.error = "Campo obrigatorio"

        if input_lugar.value:
            input_lugar.error = None
        else:
            tem_erro = True
            input_lugar.error = "Campo obrigatorio"



        if not tem_erro:
            input_nome.value = ""
            input_sala.value = ""
            input_data.value = ""
            input_preco.value = ""
            input_lugar.value = ""

            navegar(route="/segunda_tela")


    # Navegar

    def navegar(route):
        asyncio.create_task(
            page.push_route(route)
        )

    # Gerenciar as telas (routes)
    def route_change():
        page.views.clear()

        page.views.append(
            View(
                route="/",
                controls=[
                    flet.AppBar(
                        title="Cadastar filme",
                        bgcolor=Colors.DEEP_PURPLE_500,
                    ),
                    input_nome,
                    input_sala,
                    input_preco,
                    input_data,
                    input_lugar,
                    btn_salvar

                ]
            )
        )
        if page.route == "/segunda_tela":
            page.views.append(
                View(
                    route="/segunda_tela",
                    controls=[
                        flet.AppBar(
                            title="Fime Cadastrado:",

                        ),
                        Container(
                            Column([

                                Row([
                                    Icon(Icons.MOVIE_FILTER, color=Colors.DEEP_PURPLE_200, size=20),
                                    text,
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
            await page.push_route(top_view.route)

    # Componentes
    text = Text("{ input_nome.value}")
    text_sala = Text(" {input_sala.value}")
    text_preco = Text(" {input_preco.value}")
    text_data = Text(" {input_data.value}")
    text_lugar = Text(" {input_lugar.value}")
    input_nome = TextField(label="Nome do filme:")
    input_sala = TextField(label="Sala:")
    input_preco = TextField(label="Preço R$:")
    input_data = TextField(label="Data:")
    input_lugar = TextField(label="Lugar:")
    btn_salvar = OutlinedButton("Salvar", on_click=ingresso)


    # Eventos
    page.on_route_change = route_change
    page.on_view_pop = view_pop

    route_change()


flet.run(main)
