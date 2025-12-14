import telebot
from deep_translator import GoogleTranslator

user_lang = {}
user_history = {}

TOKEN = "8520575413:AAEccIAujdNPucjfxim61jQkeUqbyhoWA78"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id,
                     "Привет! Я бот-переводчик 🌍\n"
        "Отправь мне текст — я переведу.\n\n"
        "Команды:\n"
        "/enru — английский → русский\n"
        "/ruen — русский → английский\n"
        "/swap — поменять направление\n"
        "/history — показать последние переводы\n"
        "/help — помощь")
    
@bot.message_handler(commands=['enru'])
def set_enru(message):
    user_lang[message.chat.id] = ('en', 'ru')
    bot.send_message(message.chat.id, "English to Russian enabled ")

@bot.message_handler(commands=['ruen'])
def set_ruen(message):
    user_lang[message.chat.id] = ('ru', 'en')
    bot.send_message(message.chat.id, "Russian to English enabled")

@bot.message_handler(commands=['swap'])
def swap_lang(message):
    chat_id = message.chat.id
    src, dest = user_lang.get(chat_id, ('en', 'ru'))
    user_lang[chat_id] = (dest, src)
    bot.send_message(chat_id, f"i have changed direction {src} -> {dest}")

@bot.message_handler(commands=['history'])
def show_history(message):
    chat_id = message.chat.id
    hist = user_history.get(chat_id, [])
    if not hist:
        bot.send_message(chat_id, "History is empty")
        return
    text = "Last translated words: \n"
    for orig, trans in hist[-5:]:
        text += f"{orig} -> {trans}\n"
    bot.send_message(chat_id, text)

@bot.message_handler(commands=['help'])
def help(message):
    bot.send_message(message.chat.id, "Напиши текст — я переведу. Используй /enru или /ruen для смены направления.")

@bot.message_handler(func=lambda m: True)
def translate_text(message):
    chat_id = message.chat.id
    src, dest = user_lang.get(chat_id, ('en', 'ru'))
    try:
        translated = GoogleTranslator(source=src, target=dest).translate(message.text)
        bot.send_message(chat_id, f"Перевод: {translated}")
        user_history.setdefault(chat_id, []).append((message.text, translated))
        if len(user_history[chat_id]) > 50:
            user_history[chat_id].pop(0)
    except Exception as e:
        bot.send_message(chat_id, f"Error, try again ({e})")

bot.polling(none_stop=True)