import requests 
import flet as ft


# Função MAIN
def main(page: ft.Page): 
    page.title = "Busca CEP - Bravo"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER   

    text_cep = ft.TextField(text_align=ft.TextAlign.LEFT, width=100, )    
    text_alert = ft.Text(value="Digite o CEP sem '-'. Apenas Números", text_align=ft.TextAlign.CENTER, width=100)


    def search_cep():
        url = f"https://viacep.com.br/ws/{text_cep.value}/json/"

        response = requests.get(url)

    # Adiciona os elementos na página
    page.add(
        ft.Row(
            [
                text_cep,
                ft.TextButton(content="Buscar", on_click=search_cep),
                text_alert
            ],
            alignment=ft.MainAxisAlignment.CENTER,
        ),
    )

# Executa o app
ft.app(target=main)