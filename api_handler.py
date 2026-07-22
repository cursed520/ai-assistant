import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()  # загружаем переменные из .env

API_KEY = os.getenv("OPENROUTER_API_KEY")
def get_ai_response(user_text):
    url = 'https://openrouter.ai/api/v1/chat/completions'
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {API_KEY}'
    }
    data = {
        'model': 'openrouter/free',
        'messages': [
            {'role': 'user', 'content': user_text}
        ]
    }
    try:
        response = requests.post(url, headers=headers, json=data)
        if response.status_code == 200:
            response_json = response.json()
            bot_reply = response_json['choices'][0]['message']['content']
            return bot_reply
        else:
            return f"Ошибка API: {response.status_code}"

    except requests.exceptions.RequestException:
            return "Ошибка соединения. Проверь интернет."


