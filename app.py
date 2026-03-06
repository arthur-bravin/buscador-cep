import requests 
import flet as ft

# Função MAIN
def main(page: ft.Page): 
    # Título da página
    page.title = "Busca CEP - Bravo"    
    page.vertical_alignment = ft.MainAxisAlignment.CENTER  

    # Habilitação do scroll da página 
    page.scroll = ft.ScrollMode.ALWAYS
    # Define tema "claro"
    page.theme_mode = ft.ThemeMode.LIGHT

    # Campo para inserção do CEP
    text_cep = ft.TextField(text_align=ft.TextAlign.LEFT, width=500, )    
    # Texto de mensagem
    text_alert = ft.Text(value="Informe o CEP", color=ft.Colors.GREEN, text_align=ft.TextAlign.LEFT, width=500)

    # Campos com retorno da requisição
    # Campo de CEP - RETORNO
    text_resp_cep = ft.TextField(label="CEP", text_align=ft.TextAlign.LEFT, width=500, read_only=True)  
    # Campo de Logradouro - RETORNO
    text_resp_logradouro = ft.TextField(label="Logradouro", text_align=ft.TextAlign.LEFT, width=500, read_only=True) 
    # Campo de Complemento - RETORNO 
    text_resp_complemento = ft.TextField(label="Ccomplemento", text_align=ft.TextAlign.LEFT, width=500, read_only=True) 
    # Campo de Unidade - RETORNO 
    text_resp_unidade = ft.TextField(label="UnidadeP", text_align=ft.TextAlign.LEFT, width=500, read_only=True)  
    # Campo de Bairro - RETORNO
    text_resp_bairro = ft.TextField(label="Bairro", text_align=ft.TextAlign.LEFT, width=500, read_only=True)  
    # Campo de Localidade - RETORNO
    text_resp_localidade = ft.TextField(label="Localidade", text_align=ft.TextAlign.LEFT, width=500, read_only=True)  
    # Campo de UF - RETORNO
    text_resp_uf = ft.TextField(label="UF", text_align=ft.TextAlign.LEFT, width=500, read_only=True)  
    # Campo de Estado - RETORNO
    text_resp_estado = ft.TextField(label="Estado", text_align=ft.TextAlign.LEFT, width=500, read_only=True)  
    # Campo de Regiao - RETORNO
    text_resp_regiao = ft.TextField(label="Região", text_align=ft.TextAlign.LEFT, width=500, read_only=True)  
    # Campo de IBGE - RETORNO
    text_resp_ibge = ft.TextField(label="IBGE", text_align=ft.TextAlign.LEFT, width=500, read_only=True)  
    # Campo de GIA - RETORNO
    text_resp_gia = ft.TextField(label="GIA", text_align=ft.TextAlign.LEFT, width=500, read_only=True)  
    # Campo de DDD - RETORNO
    text_resp_ddd = ft.TextField(label="DDD", text_align=ft.TextAlign.LEFT, width=500, read_only=True)  
    # Campo de SIAFI - RETORNO
    text_resp_siafi = ft.TextField(label="SIAFI", text_align=ft.TextAlign.LEFT, width=500, read_only=True)   

    def search_cep():
        # URL base da requisição
        url = f"https://viacep.com.br/ws/{text_cep.value}/json/"

        # Chamada da API "VIACEP"
        response = requests.get(url)

        # Valida retorno
        if response.status_code == 200:
            data = response.json()
            
            # Gravação dos campos retornados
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
        else:
            text_alert.value = "Não foi possível buscar o CEP desejado!!!"
            text_alert.color = ft.Colors.RED

    # Adiciona os elementos na página
    page.add(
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
        ft.Row([ft.Text(value="--------------------------------------------------------------------------------------", 
                        margin=ft.margin.only(bottom=40))]), 
        ft.Row([text_resp_cep,]),      
        ft.Row([text_resp_logradouro,text_resp_complemento]),  
        ft.Row([text_resp_unidade,text_resp_bairro]), 
        ft.Row([text_resp_localidade,text_resp_uf]), 
        ft.Row([text_resp_estado,text_resp_regiao]), 
        ft.Row([text_resp_ibge,text_resp_gia]), 
        ft.Row([text_resp_ddd,text_resp_siafi]), 
    )

# Executa o app
ft.app(target=main)