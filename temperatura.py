import requests,os
from dotenv import load_dotenv

# load_dotenv()
# key = os.getenv("api_key")
api_key = "2a711ec9b14c4850b6b15934253007"
link = "http://api.weatherapi.com/v1/current.json"


def obter_temperatura (cidade):
    
    parametros = {
        "key": api_key,
        "q": cidade,
        "lang":"pt"
    }
    resposta = requests.get(link,params=parametros)
    dados = resposta.json()
   
    if resposta.status_code == 200:
         localidade = dados['location']['name']
         temperatura = dados['current']['temp_c']
         descricao = dados['current']['condition']['text']
         return f"Cidade: {localidade}\n{temperatura:1}°C\n{descricao}"

    else:
         return "Cidade não encontrada."
    
