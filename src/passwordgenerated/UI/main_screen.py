import flet as ft

from passwordgenerated.password_generate import collect_password


def create_main_screen(page: ft.Page):
    password_output = ft.Text(
        "Здесь появится ваш пароль",
        size=16,
        color="#8C8CA3",
        selectable=True,
        text_align=ft.TextAlign.CENTER,
    )

    length_field = ft.TextField(
        label="Длина пароля",
        hint_text="Например, 16",
        value="16",
        keyboard_type=ft.KeyboardType.NUMBER,
        text_size=16,
        color="#FFFFFF",
        cursor_color="#00E5FF",
        border_color="#343449",
        focused_border_color="#A855F7",
        bgcolor="#151522",
        border_radius=12,
        content_padding=16,
    )

    status_text = ft.Text(
        "",
        size=12,
        color="#FF6B8A",
        text_align=ft.TextAlign.CENTER,
    )

    async def generate_password(e):
        raw_length = (length_field.value or "").strip()

        try:
            length = int(raw_length)
        except ValueError:
            status_text.value = "Введите целое число."
            status_text.color = "#FF6B8A"
            page.update()
            return

        if length <= 0:
            status_text.value = "Длина должна быть больше нуля."
            status_text.color = "#FF6B8A"
            page.update()
            return

        if length > 256:
            status_text.value = "Для этого интерфейса максимум — 256 символов."
            status_text.color = "#FF6B8A"
            page.update()
            return

        password_output.value = collect_password(length)
        password_output.color = "#FFFFFF"
        status_text.value = f"Пароль создан · {length} символов"
        status_text.color = "#00E5FF"
        page.update()

    async def copy_password(e):
        password = password_output.value

        if not password or password == "Здесь появится ваш пароль":
            status_text.value = "Сначала сгенерируйте пароль."
            status_text.color = "#FF6B8A"
            page.update()
            return

        clipboard = ft.Clipboard()
        await clipboard.set(password)

        status_text.value = "Пароль скопирован."
        status_text.color = "#00E5FF"
        page.update()

    title = ft.Column(
        controls=[
            ft.Text(
                "PASSWORD",
                size=13,
                weight=ft.FontWeight.BOLD,
                color="#00E5FF",
                text_align=ft.TextAlign.CENTER,
            ),
            ft.Text(
                "GENERATOR",
                size=30,
                weight=ft.FontWeight.BOLD,
                color="#FFFFFF",
                text_align=ft.TextAlign.CENTER,
            ),
            ft.Text(
                "Создайте надёжный пароль за пару секунд",
                size=13,
                color="#85859B",
                text_align=ft.TextAlign.CENTER,
            ),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=5,
    )

    result_card = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text(
                    "ВАШ ПАРОЛЬ",
                    size=11,
                    weight=ft.FontWeight.BOLD,
                    color="#A855F7",
                ),
                password_output,
                ft.OutlinedButton(
                    "Скопировать",
                    icon=ft.Icons.CONTENT_COPY,
                    on_click=copy_password,
                    style=ft.ButtonStyle(
                        color="#00E5FF",
                        side=ft.BorderSide(1, "#00E5FF"),
                        shape=ft.RoundedRectangleBorder(radius=10),
                    ),
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=18,
        ),
        padding=22,
        bgcolor="#151522",
        border=ft.Border.all(1, "#343449"),
        border_radius=18,
        width=380,
    )

    generate_button = ft.Button(
        "Сгенерировать пароль",
        icon=ft.Icons.AUTO_AWESOME,
        on_click=generate_password,
        width=380,
        height=52,
        style=ft.ButtonStyle(
            bgcolor="#8B5CF6",
            color="#FFFFFF",
            shape=ft.RoundedRectangleBorder(radius=12),
        ),
    )

    page.add(
        ft.SafeArea(
            content=ft.Container(
                expand=True,
                alignment=ft.Alignment.CENTER,
                content=ft.Column(
                    controls=[
                        title,
                        ft.Container(height=12),
                        ft.Container(
                            content=length_field,
                            width=380,
                        ),
                        generate_button,
                        result_card,
                        status_text,
                        ft.Container(expand=True),
                        ft.Text(
                            "OSMART  ·  PASSWORD GENERATOR",
                            size=10,
                            color="#55556A",
                            text_align=ft.TextAlign.CENTER,
                        ),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=16,
                    scroll=ft.ScrollMode.AUTO,
                ),
                padding=12,
            ),
            expand=True,
        )
    )
