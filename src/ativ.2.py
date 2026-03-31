import asyncio

import flet
from flet import ThemeMode, View, Colors, Button, TextField, OutlinedButton, Text


def main(page: flet.Page):
    # Configurações

    page.title = "Exemplo de Navegação"
    page.theme_mode = ThemeMode.DARK
    page.window.width = 400
    page.window.height = 700

    # Funções

    def salvar_nome():
        text.value = f"Bom dia, {input_nome.value}"
        text_cpf.value = f"CPF: {input_cpf.value}"
        text_email.value = f"Email: {input_email.value}"
        text_salario.value = f"Salário: R$ {input_salario.value} "

        tem_erro = False
        if input_nome.value:
            input_nome.error = None
        else:
            tem_erro = True
            input_nome.error = "Campo obrigatorio"

        if input_cpf.value:
            input_cpf.error = None
        else:
            tem_erro = True
            input_cpf.error = "Campo obrigatorio"

        if input_email.value:
            input_email.error = None
        else:
            tem_erro = True
            input_email.error = "Campo obrigatorio"

        if input_salario.value:
            input_salario.error = None
        else:
            tem_erro = True
            input_salario.error = "Campo obrigatorio"

        if not tem_erro:
            input_nome.value = ""
            input_nome.value = ""
            input_nome.value = ""
            input_nome.value = ""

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
                        title="Primeira página",
                        bgcolor=Colors.DEEP_PURPLE_200,
                    ),
                    input_nome,
                    input_cpf,
                    input_email,
                    input_salario,
                    btn_salvar,

                ]
            )
        )
        if page.route == "/segunda_tela":
            page.views.append(
                View(
                    route="/segunda_tela",
                    controls=[
                        flet.AppBar(
                            title="Segunda página",

                        ),
                        text,
                        text_cpf,
                        text_email,
                        text_salario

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
    text_cpf = Text(" {input_cpf.value}")
    text_email = Text(" {input_email.value}")
    text_salario = Text(" {input_salario.value}")
    input_nome = TextField(label="Nome:")
    input_cpf = TextField(label="CPF:")
    input_email = TextField(label="E-mail:")
    input_salario = TextField(label="Salario:")
    btn_salvar = OutlinedButton("Salvar", on_click=salvar_nome)

    # Eventos
    page.on_route_change = route_change
    page.on_view_pop = view_pop

    route_change()


flet.run(main)
