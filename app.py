from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from openai import OpenAI
import os

app = Flask(__name__)
CORS(app)

# 🔑 OpenAI API Кілті (Егер жоқ болса, бот базалық жауаптармен жұмыс істей береді)
client = OpenAI(api_key="sk-proj-xxxxxxxxxxxx")

# 📍 Университет базасы
university_data = {
    "мед": "Медицинский пункт: 1 этаж, каб. 107. Работает с 9:00 до 17:00. 🏥",
    "врач": "Врач принимает в медпункте на 1 этаже, каб. 107. 🩺",
    "столо": "Столовая на 1 этаже. Обед обычно с 12:00 до 14:00. 🍕",
    "еда": "Поесть можно в столовой (1 этаж) или в буфете (2 этаж). 🍔",
    "библио": "Библиотека: 1 этаж. Там есть коворкинг и бесплатный Wi-Fi. 📚",
    "справка": "Справки выдает Деканат (3 этаж, каб. 305) или ЦОС на 1 этаже. 📄",
    "деканат": "Деканат находится на 3 этаже, кабинет 305. 🏢",
    "приемн": "Приемная комиссия находится на 2 этаже. 🎓",
    "физр": "Спортзал и физкультура находятся на 3 этаже. У нас есть всё необходимое оборудование! 🏀👟",
    "спорт": "Спортивный зал расположен на 3 этаже. Ждем вас на тренировку! 💪",
    "пароль": "Wi-Fi в универе: META_GUEST, пароль не требуется. 📶",
    "расписан": "Расписание можно посмотреть на стенде у входа или в приложении университета. 🗓️",
    "туалет": "Туалеты расположены в конце каждого коридора рядом с лестницами. 🚻"
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    try:
        data = request.json
        question = data.get("question", "").lower().strip()

        if not question:
            return jsonify({"answer": "Напиши вопрос 😊"})

        # 1. Сначала ищем в базе (Локальды іздеу)
        for key, value in university_data.items():
            if key in question:
                return jsonify({"answer": value})

        # 2. Если в базе нет, пробуем OpenAI (AI көмегі)
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "Ты навигатор университета META. Отвечай кратко и вежливо."},
                    {"role": "user", "content": question}
                ]
            )
            return jsonify({"answer": response.choices[0].message.content})
        
        except Exception:
            # AI қате берсе (кілт дұрыс болмаса), осы жауап шығады
            return jsonify({"answer": "Кешіріңіз, мен бұл сұраққа жауап таба алмадым. Медпункт, асхана немесе спортзал туралы сұрап көріңіз! 🎓"})

    except Exception as e:
        return jsonify({"answer": f"Жүйелік қате: {str(e)}"})

# Render-ге арналған баптау (Бұл бөлімді өзгертпеңіз)
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)