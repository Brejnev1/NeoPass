import flet as ft

from passwordgenerated.UI.main_screen import create_main_screen


def main(page: ft.Page):
    page.title = "Password Generator | OSmart"
    page.window.width = 520
    page.window.height = 680
    page.window.min_width = 420
    page.window.min_height = 560
    page.bgcolor = "#0A0A12"
    page.padding = 24

    create_main_screen(page)


if __name__ == "__main__":
    ft.run(main)
