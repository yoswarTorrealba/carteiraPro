import customtkinter


def mostrar_emprestimos(area_principal):

    mostrar_creditos = customtkinter.CTkFrame(
        area_principal
    )

    mostrar_creditos.pack(
        fill="both",
        expand=True
    )

    label = customtkinter.CTkLabel(
        mostrar_creditos,
        text="Empréstimos",
        font=("Segoe UI", 30, "bold"),
        text_color="#000"
    )

    label.pack(pady=20)