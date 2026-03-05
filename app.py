import requests 
import flet as ft

# Função MAIN
def main(page: ft.Page): 
    page.title = "Busca CEP - Bravo"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER   
    page.scroll = ft.ScrollMode.ALWAYS
    page.theme_mode = ft.ThemeMode.LIGHT

    text_cep = ft.TextField(text_align=ft.TextAlign.LEFT, width=500, )    
    text_alert = ft.Text(text_align=ft.TextAlign.LEFT, width=500)
    text_resp_cep = ft.TextField(label="CEP", text_align=ft.TextAlign.LEFT, width=500, read_only=True)  
    text_resp_logradouro = ft.TextField(label="Logradouro", text_align=ft.TextAlign.LEFT, width=500, read_only=True)  
    text_resp_complemento = ft.TextField(label="Ccomplemento", text_align=ft.TextAlign.LEFT, width=500, read_only=True)  
    text_resp_unidade = ft.TextField(label="UnidadeP", text_align=ft.TextAlign.LEFT, width=500, read_only=True)  
    text_resp_bairro = ft.TextField(label="Bairro", text_align=ft.TextAlign.LEFT, width=500, read_only=True)  
    text_resp_localidade = ft.TextField(label="Localidade", text_align=ft.TextAlign.LEFT, width=500, read_only=True)  
    text_resp_uf = ft.TextField(label="UF", text_align=ft.TextAlign.LEFT, width=500, read_only=True)  
    text_resp_estado = ft.TextField(label="Estado", text_align=ft.TextAlign.LEFT, width=500, read_only=True)  
    text_resp_regiao = ft.TextField(label="Região", text_align=ft.TextAlign.LEFT, width=500, read_only=True)  
    text_resp_ibge = ft.TextField(label="IBGE", text_align=ft.TextAlign.LEFT, width=500, read_only=True)  
    text_resp_gia = ft.TextField(label="GIA", text_align=ft.TextAlign.LEFT, width=500, read_only=True)  
    text_resp_ddd = ft.TextField(label="DDD", text_align=ft.TextAlign.LEFT, width=500, read_only=True)  
    text_resp_siafi = ft.TextField(label="SIAFI", text_align=ft.TextAlign.LEFT, width=500, read_only=True)   

    def search_cep():
        url = f"https://viacep.com.br/ws/{text_cep.value}/json/"

        response = requests.get(url)
        data = response.json()
        
        text_resp_cep.value = data["cep"]
        text_resp_logradouro.value = data["logradouro"] 
        text_resp_complemento.value = data["complemento"]  
        text_resp_unidade.value = data["unidade"]   
        text_resp_bairro.value = data["bairro"] 
        text_resp_localidade.value = data["localidade"]   
        text_resp_uf.value = data["uf"]   
        text_resp_estado.value = data["estado"]   
        text_resp_regiao.value = data["regiao"]  
        text_resp_ibge.value = data["ibge"]  
        text_resp_gia.value = data["gia"]  
        text_resp_ddd.value = data["ddd"]   
        text_resp_siafi.value = data["siafi"]   

    # Adiciona os elementos na página
    page.add(
        ft.Row([ft.Text(value="Informe o CEP")]), 
        ft.Row(
            [
                text_cep,
                ft.TextButton(content="Buscar", 
                              style=ft.ButtonStyle(bgcolor=ft.Colors.GREEN, 
                                                   color=ft.Colors.WHITE, 
                                                   padding=ft.Padding.all(20)),  on_click=search_cep),
                text_alert
            ],
        ),
        ft.Row([]),   
        ft.Row([ft.Text(value="--------------------------------------------------------------------------------------")]), 
        ft.Row([]),   
        ft.Row([text_resp_cep,]),      
        ft.Row([text_resp_logradouro,]),  
        ft.Row([text_resp_complemento,]), 
        ft.Row([text_resp_unidade,]), 
        ft.Row([text_resp_bairro,]), 
        ft.Row([text_resp_localidade,]), 
        ft.Row([text_resp_uf,]), 
        ft.Row([text_resp_estado,]), 
        ft.Row([text_resp_regiao,]), 
        ft.Row([text_resp_ibge,]), 
        ft.Row([text_resp_gia,]), 
        ft.Row([text_resp_ddd,]), 
        ft.Row([text_resp_siafi,]), 
    )

# Executa o app
ft.app(target=main)