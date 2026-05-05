import asyncio

import flet
from flet import ThemeMode, Text, TextField, OutlinedButton, Column, CrossAxisAlignment, Container, Colors, FontWeight, \
    View, FloatingActionButton, Icons, Button, ListView, Card, Row, Icon, ListTile, PopupMenuButton, PopupMenuItem, Dropdown, DropdownOption

class Perfil:
    def __init__(self, nome, prof, sexo):
        self.nome = nome
        self.prof = prof
        self.sexo = sexo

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

    def montar_lista_texto():
        list_view.controls.clear()
        for item in lista_dados:
            list_view.controls.append(
                Text(item)
            )

    def montar_lista_card():
        list_view.controls.clear()

        for item in lista_dados:
            list_view.controls.append(
                Card(
                    height=50,
                    content=Row([
                            Icon(Icons.PERSON),
                            Text(item)
                            ],
                            margin=8
                    ),

                )
            )

    def definir_foto(p1):
        if p1 == "Masculino":
            return Icon(Icons.MAN)

        elif p1 == "Feminino":
            return Icon(Icons.WOMAN)


    def montar_lista_padrao():
        list_view.controls.clear()

        for item in lista_dados:
            list_view.controls.append(
                ListTile(
                    leading=definir_foto(item.sexo),
                    title=item.nome,
                    subtitle=item.prof,
                    trailing=PopupMenuButton(
                        icon=Icons.MORE_VERT,
                        items=[
                            PopupMenuItem("Ver detalhes", icon=Icons.REMOVE_RED_EYE),
                            PopupMenuItem("Excluir", icon=Icons.DELETE, on_click=lambda: excluir(item)),
                        ]
                    ),

                )
            )


    def excluir(item):
        lista_dados.remove(item)
        montar_lista_padrao()



    def salvar_dados():
        nome = input_nome.value.strip()
        prof = input_prof.value.strip()
        sexo = input_sex.value.strip()

        tem_erro = False
        if nome:
            input_nome.error = None
        else:
            tem_erro = True
            input_nome.error = "Campo obrigatorio"

        if prof:
            input_prof.error = None
        else:
            tem_erro = True
            input_prof.error = "Campo obrigatorio"

        if sexo:
            input_sex.error = None
        else:
            tem_erro = True
            input_sex.error = "Campo obrigatorio"

        if not tem_erro:
            pessoa = Perfil(nome=nome, prof=prof, sexo=sexo)
            lista_dados.append(pessoa)
            input_nome.value = ""
            input_prof.value = ""
            input_sex.value = ""



        montar_lista_texto()
        montar_lista_card()
        montar_lista_padrao()

    # Gerenciar as telas(routes)
    def route_change():
        page.views.clear()

        page.views.append(
            View(
                route="/",
                controls=[
                    flet.AppBar(
                        title="Exemplos de Listas",
                        bgcolor=Colors.BLUE_GREY_400
                    ),
                    flet.Button("Lista de texto", on_click=lambda: navegar("/lista_texto")),
                    flet.Button("Lista de Card", on_click=lambda: navegar("/lista_card")),
                    flet.Button("Lista padrão Android", on_click=lambda: navegar("/lista_padrao"))
                ]
            )
        )

        if page.route == "/lista_texto":
            montar_lista_texto()
            page.views.append(
                View(
                    route="/lista_texto",
                    controls=[
                        flet.AppBar(
                            title="Lista de texto",
                        ),
                        input_nome,
                        btn_salvar,
                        list_view
                    ]
                )
            )
        elif page.route == "/lista_card":
            montar_lista_card()
            page.views.append(
                View(
                    route="/lista_card",
                    controls=[
                        flet.AppBar(
                            title="Lista de Card",
                        ),
                        input_nome,
                        btn_salvar,
                        list_view
                    ]
                )
            )
        elif page.route == "/lista_padrao":
            montar_lista_padrao()
            page.views.append(
                View(
                    route="/lista_padrao",
                    controls=[
                        flet.AppBar(
                            title="Lista padrão Android",
                        ),
                        list_view
                    ],
                    floating_action_button=FloatingActionButton(
                        icon=Icons.ADD,
                        on_click=lambda : navegar("/form_cadastro"),
                    )
                )
            )
        elif page.route == "/form_cadastro":
            page.views.append(
                View(
                    route="/form_cadastro",
                    controls=[
                        flet.AppBar(
                            title="Cadastro",
                        ),
                        input_nome,
                        input_prof,
                        input_sex,
                        btn_salvar,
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
    input_nome = TextField(label="Nome", hint_text="Digite seu nome", on_submit=salvar_dados)

    input_prof = TextField(label="Profissão", hint_text="Digite sua profissão", on_submit=salvar_dados)

    input_sex = Dropdown(
            label="Sexo",
            editable=True,
            options=[
                DropdownOption("Feminino"),
                DropdownOption("Masculino"),
            ],
        )


    btn_salvar = Button("Salvar", width=400, on_click=lambda: salvar_dados())

    list_view = ListView(height=500)

    # eventos
    page.on_route_change = route_change
    page.on_view_pop = view_pop

    route_change()

flet.run(main)
