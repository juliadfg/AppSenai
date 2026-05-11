import flet as ft
from flet import ThemeMode, Text, TextField, Column, Container, Colors, FontWeight, ElevatedButton, Row, View

from models import get_encomenda_por_codigo, get_movimentacoes_por_pacote

def main(page: ft.Page):
    page.title = "Primeira tela"
    page.theme_mode = ThemeMode.DARK
    page.window.width = 400
    page.window.height = 800
    page.bgcolor = "#f4fdaf"

    dados_rastreio = {"pacote": None, "movimentacoes": []}

    def navegar(route):
        page.route = route
        route_change()

    def buscar_e_rastrear(e):
        codigo = input_codigo.value.strip()
        print(f"[DEBUG] Buscando o código: {codigo}")
        if not codigo:
            input_codigo.error_text = "Insira um código válido"
            page.update()
            return

        pacote = get_encomenda_por_codigo(codigo)
        print(f"[DEBUG] Resposta do pacote: {pacote}")

        if not pacote:
            input_codigo.error_text = "Encomenda não encontrada"
            page.update()
            return

        print("[DEBUG] Encomenda encontrada! Buscando movimentações...")
        movs = get_movimentacoes_por_pacote(pacote["id"])
        print(f"[DEBUG] Movimentações encontradas: {len(movs)}")

        dados_rastreio["pacote"] = pacote
        dados_rastreio["movimentacoes"] = movs
        input_codigo.error_text = None

        print("[DEBUG] Chamando navegação para /rastrear_encomenda")
        navegar("/rastrear_encomenda")

        # Busca os dados na API
        pacote = get_encomenda_por_codigo(codigo)
        if not pacote:
            input_codigo.error_text = "Encomenda não encontrada"
            page.update()
            return
            # Se achou o pacote, busca o histórico de movimentações dele
        movs = get_movimentacoes_por_pacote(pacote["id"])

            # Salva no estado local e muda de tela
        dados_rastreio["pacote"] = pacote
        dados_rastreio["movimentacoes"] = movs
        input_codigo.error_text = None
        navegar("/rastrear_encomenda")

    text = Text()

    input_codigo = TextField(
        label="Insira o código de rastreamento",
        border_radius=15,
        bgcolor=Colors.DEEP_PURPLE_900,
        border_color=Colors.TRANSPARENT,
        filled=True
    )

    btn_acompanhar = ElevatedButton(
        "Rastrear encomenda",
        bgcolor=Colors.LIGHT_GREEN_500,
        color=Colors.WHITE,
        width=300,
        height=50,
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=15)),
        on_click=buscar_e_rastrear,
    )

    def route_change():
        page.views.clear()
        page.views.append(
            View(
                route="/",
                controls=[

                    Container(
                        Column([Text("Logística FlashLog ", weight=FontWeight.BOLD, size=36,
                                     color=Colors.LIGHT_GREEN_500, ),
                                Text("Movimente-se com a FlashLog!",
                                     weight=FontWeight.BOLD, ), input_codigo, btn_acompanhar], spacing=15)
                        ,padding=20


                    ),

                    Container(
                        Column([
                            Row([
                                Text("Histórico de Encomendas", weight=FontWeight.BOLD, size=20),
                                Text("Limpar", color=Colors.LIGHT_GREEN_200, size=12, weight=FontWeight.BOLD),
                            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),

                        ]),
                        padding=20
                    ),
                ],
                expand=True

            )
        )

        if page.route == "/rastrear_encomenda" and dados_rastreio["pacote"]:
            p = dados_rastreio["pacote"]
            movs = dados_rastreio["movimentacoes"]


            lista_mov_widgets = []
            if not movs:
                lista_mov_widgets.append(Text("Nenhuma movimentação registrada.", color=Colors.DEEP_PURPLE_700))
            for m in movs:
                cidade_atual = m.get('cidade', 'Não informada')
                icone_status = ft.Icons.CHECK_CIRCLE if "Entregue" in m['tipo'] else ft.Icons.LOCATION_ON

                lista_mov_widgets.append(
                    Container(
                        content=Row([
                            ft.Icon(icone_status, color=Colors.LIGHT_GREEN_500, size=24),
                            Column([
                                Text(cidade_atual, weight=FontWeight.BOLD, size=16, color=Colors.BLACK),
                                Text(f"{m['tipo']}", size=13, color=Colors.DEEP_PURPLE_700),
                                Text(f"Data: {m['data_movimentacao']}", size=11, color=Colors.DEEP_PURPLE_900)
                            ], spacing=2)
                        ]),
                        padding=8,
                        border=ft.Border(left=ft.BorderSide(2, Colors.LIGHT_GREEN_200))
                    )
                )

            page.views.append(
                View(
                    route="/rastrear_encomenda",
                    controls=[

                        Row([
                            ft.IconButton(
                                icon=ft.Icons.ARROW_BACK,
                                on_click=view_pop,
                                icon_color=Colors.LIGHT_GREEN_500
                            ),
                            Text("Detalhes do Rastreio", size=20, weight=FontWeight.BOLD)
                        ]),

                        Container(
                            Column([
                                Text("Código de Rastreamento", size=12, weight=FontWeight.W_100),
                                Text(p["codigo_rastreio"], size=22, color=Colors.LIGHT_GREEN_200, weight=FontWeight.BOLD),
                                Row([
                                    Container(
                                        Column([
                                            Text("Status Atual:", size=11),
                                            Text(p["status_atual"], weight=FontWeight.BOLD, size=14),
                                        ]),
                                        bgcolor=Colors.LIGHT_GREEN_200, border_radius=11, padding=8, expand=True
                                    ),
                                    Container(
                                        Column([
                                            Text("Remetente:", size=11),
                                            Text(p["remetente"] if p["remetente"] else "Não informado",
                                                 weight=FontWeight.BOLD, size=14),
                                        ]),
                                        bgcolor=Colors.LIGHT_GREEN_500, border_radius=11, padding=8, expand=True
                                    )
                                ], spacing=10),
                            ], spacing=10),
                            border_radius=10, bgcolor=Colors.DEEP_PURPLE_700, width=360, padding=15, margin=10,
                        ),

                        Container(
                            Row([
                                Container(
                                    Column([
                                        ft.Icon(ft.Icons.LOCATION_ON, color=ft.Colors.LIGHT_GREEN_200, size=24),
                                        Text("Peso do Envio", size=12, weight=FontWeight.W_300),
                                        Text(f"{p['peso']} ", size=16, weight=FontWeight.BOLD),
                                    ]),
                                    bgcolor=Colors.GREY_300, width=170, height=100, padding=10, border_radius=15,
                                ),
                                Container(
                                    Column([
                                        ft.Icon(ft.Icons.SPEED, color=ft.Colors.LIGHT_GREEN_500, size=24),
                                        Text("Dimensões", size=12, weight=FontWeight.W_300),
                                        Text(f"{p['largura']}x{p['altura']} ", size=15, weight=FontWeight.BOLD),
                                    ]),
                                    bgcolor=Colors.DEEP_PURPLE_700, width=170, height=100, padding=10, border_radius=15,
                                ),
                            ], alignment=ft.MainAxisAlignment.CENTER),
                            width=360, margin=10
                        ),

                        Container(
                            Column([
                                Text("Histórico de Movimentações", weight=FontWeight.BOLD, size=18),
                                Column(lista_mov_widgets, spacing=10)
                            ]),
                            padding=15, margin=10, bgcolor=Colors.WHITE, border_radius=15, width=360
                        )
                    ]
                )
            )
        page.update()

    def view_pop(e=None):
        if len(page.views) > 1:
            page.views.pop()
            top_view = page.views[-1]
            page.route = top_view.route
            page.update()

    page.on_route_change = route_change
    page.on_view_pop = view_pop
    route_change()


ft.run(main)
