import google.generativeai as genai
import sys

API_KEY = 'AIzaSyDcwJS05XzHyeSvT01AtdUW8vmCaJLsktY'

try: 
    genai.configure(api_key = API_KEY)
except Exception as e:
    print(f'Erro ao configurar o SDK do GEMINI: {e}')
    sys.exit(1)
    
print(f'Iniciando o modelo')

try:
    model = genai.GenerativeModel(model_name = 'gemini-2.5-flash')
except Exception as e:
    print(f'Erro ao inicializar:{e}')
    sys.exit(1)
         
print ('Gerando o conteudo')
response = model.generate_content (input('Digite sua pergunta:'))

print('\n --- RESPOSTA DO NOSSO AGENTE IA ---')
print(response.text)
print('-------------------------------------')

