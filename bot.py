import telebot
import os
from dotenv import load_dotenv
import requests
import json

# Загружаем переменные из .env
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Ассаламу алейкум братьям мусульманам, а остальным соболезную!")

@bot.message_handler(func=lambda message: True)
def chat_with_ai(message):
    user_input = message.text

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
       "model": "llama-3.1-8b-instant",
        "messages": [
            {"role": "system", "content": "Ты дружелюбный и умный ассистент. Отвечай ясно и кратко. И по делу."},
            {"role": "user", "content": user_input}
        ]
    }

    try:
        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers=headers,
            data=json.dumps(data)
        )

        response_json = response.json()

        # Проверяем, есть ли ошибка от Groq
        if "error" in response_json:
            error_msg = response_json["error"].get("message", "Неизвестная ошибка")
            bot.reply_to(message, f"⚠️ Ошибка API Groq:\n{error_msg}")
            print(response_json)  # чтобы увидеть подробности в консоли
            return

        # Получаем ответ модели
        ai_message = response_json["choices"][0]["message"]["content"]
        bot.reply_to(message, ai_message)

    except Exception as e:
        bot.reply_to(message, f"⚠️ Ошибка: {e}")
        print("Ошибка:", e)

print("🤖 Бот запущен (Groq AI)...")
bot.infinity_polling()
