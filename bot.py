import telebot
from telebot import types

TOKEN = '8685417355:AAHMP8OFxrzEbq_tFH5tP1FQYg-P01R8TZI'
WEBSITE_URL = 'https://sevensrays.github.io/industrial-internship/'  # Підстав сюди своє посилання на сайт

bot = telebot.TeleBot(TOKEN)


def get_site_markup():
    markup = types.InlineKeyboardMarkup()
    btn_site = types.InlineKeyboardButton(text="🌐 Відкрити сайт", url=WEBSITE_URL)
    markup.add(btn_site)
    return markup


@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("🛠 Наші послуги")
    btn2 = types.KeyboardButton("📞 Контакти")
    btn3 = types.KeyboardButton("🌐 Перейти на сайт")
    markup.add(btn1, btn2, btn3)

    bot.send_message(
        message.chat.id,
        f"Вітаємо, {message.from_user.first_name}! Це офіційний бот студії розробки ПЗ.\n"
        "Оберіть потрібний розділ у меню нижче:",
        reply_markup=markup
    )


@bot.message_handler(content_types=['text'])
def handle_text(message):
    if message.text == "🛠 Наші послуги":
        bot.send_message(
            message.chat.id,
            "📋 *Актуальний прайс-лист:*\n\n"
            "1. Вебсайти та PWA — від 8 000 грн\n"
            "2. Telegram-боти під ключ — від 5 000 грн\n"
            "3. Розробка Backend / API — від 10 000 грн",
            parse_mode="Markdown"
        )
    elif message.text == "📞 Контакти":
        bot.send_message(
            message.chat.id,
            "📍 Локація: м. Львів (дистанційна розробка по всій Україні)\n"
            "👨‍💻 Керівник проєктів: ФОП Насібов\n"
            "✉️ Email: devstudio.practice@example.com"
        )
    elif message.text == "🌐 Перейти на сайт":
        bot.send_message(
            message.chat.id,
            "Натисніть кнопку нижче, щоб перейти на вебсайт:",
            reply_markup=get_site_markup()
        )
    else:
        bot.send_message(
            message.chat.id,
            "Дякуємо за звернення! Менеджер отримав ваше повідомлення і зв'яжеться з вами найближчим часом."
        )


if __name__ == '__main__':
    print("Бот запущений...")
    bot.polling(none_stop=True)
