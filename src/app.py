import flet
import datetime
from flet import ThemeMode, Text, OutlinedButton, TextField, CrossAxisAlignment, Column, Container, Colors, FontWeight
from flet.controls.border_radius import horizontal


def main(page: flet.Page):
    # Configurações

    page.title = "Primeiro App"
    page.theme_mode = ThemeMode.DARK
    page.window.width = 400
    page.window.height = 700

    # Funções

    def salvar_nome():
        text.value = f"Bom dia {input_nome.value} {input_sobrenome.value}"
        page.update()

    def salvar_num():
        numero = int(input_num.value)
        if numero % 2 == 0:
            text.value = f"{numero} é par"

        else:
            text.value = f"{numero} é ímpar"
        page.update()

    def salvar_idade():
        ano_nasc = int(input_idade.value)
        idade = datetime.datetime.now().year - ano_nasc
        maioridade = ""

        if idade >= 18:
            maioridade = "maior"

        else:
            maioridade = "menor"

        text_idade.value = f"Você tem {idade} anos e é {maioridade} de idade"

    # Componentes
    text_idade = Text()
    text_par_impar = Text()
    text = Text("")
    input_nome = TextField(label="Nome")
    input_sobrenome = TextField(label="Sobrenome")
    btn_salvar = OutlinedButton("Salvar", on_click=salvar_nome)
    input_num = TextField(label="Numero")
    btn_salvar_num = OutlinedButton("Verificar", on_click=salvar_num)
    input_idade = TextField(label="Ano de nascimento")
    btn_salvar_idade = OutlinedButton("Confirmar", on_click=salvar_idade)
    text_idade = Text()
    text_par_impar = Text()
    text = Text("")

    # Construção da tela

    page.add(
        Column(
            [
                Container(
                    Column(
                        [
                            Text("Atividade 1", weight=FontWeight.BOLD, size=24),
                            input_nome,
                            input_sobrenome,
                            btn_salvar
                        ],
                        horizontal_alignment=CrossAxisAlignment.CENTER,
                    ),
                    bgcolor=Colors.DEEP_PURPLE_200,
                    padding=15,
                    border_radius=10,
                    width=400,

                ),
                Container(
                    Column(
                        [
                            Text("Atividade 2", weight=FontWeight.BOLD, size=24),
                            input_num,
                            btn_salvar_num,
                            text_par_impar
                        ],
                        horizontal_alignment=CrossAxisAlignment.CENTER,
                    ),
                    bgcolor=Colors.DEEP_PURPLE_400,
                    padding=15,
                    border_radius=10,
                    width=400,

                ),
                Container(
                    Column(
                        [
                            Text("Atividade 3", weight=FontWeight.BOLD, size=24),
                            input_idade,
                            btn_salvar_idade,
                            text,
                            text_idade

                        ],
                        horizontal_alignment=CrossAxisAlignment.CENTER,
                    ),
                    bgcolor=Colors.DEEP_PURPLE_600,
                    padding=15,
                    border_radius=10,
                    width=400,
                )

            ],
            width=400,
            horizontal_alignment=CrossAxisAlignment.CENTER
        ),
    )

flet.run(main)
