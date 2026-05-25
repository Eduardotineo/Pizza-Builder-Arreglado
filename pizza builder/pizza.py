import flet as ft

def main(page: ft.Page):

    def cambiar(e):
        pepperoni.visible = switchPep.value
        Hongos.visible = switchHongos.value
        pina.visible = switchPina.value
        page.update()

    base = ft.Image(src="assets/pizzabase.png", width=300, height=300)
    pepperoni = ft.Image(src="assets/pepperoni.png", visible=False, width=300, height=300)
    Hongos = ft.Image(src="assets/hongos.png", visible=False, width=300, height=300)
    pina = ft.Image(src="assets/piña.png", visible=False, width=300, height=300)

    switchPep = ft.Switch(label="Pepperoni", on_change=cambiar)
    switchHongos = ft.Switch(label="Mushrooms", on_change=cambiar)
    switchPina = ft.Switch(label="Piña", on_change=cambiar)

    page.add(
        ft.Row([
            ft.Stack([base, pepperoni, Hongos, pina]),
            ft.Column([switchPep, switchHongos, switchPina])
        ])
    )

ft.run(main=main)