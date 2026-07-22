import customtkinter as ctk
import json
import random
import re

with open('intents.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

def get_response(user_input):
    user_input = user_input.lower()
    for intent in data['intents']:
        pattern_list = intent['patterns']
        responses = intent['responses']

        for one_phrase in pattern_list:
            if one_phrase in user_input:
                return random.choice(responses)

    return "Я тебя не понял. Попробуй перефразировать."

# Тестовые вызовы
print(get_response("привет"))
print(get_response("как дела"))  # если нет такой категории - выдаст "не понял"
