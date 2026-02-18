import telebot

TOKEN = "8525004415:AAFY6OWpNey7V-BG29Jv-xjAqAbJsruPEOA"  #

bot = telebot.TeleBot(TOKEN)

users = {}

@bot.message_handler(commands=['set'])
def set_name(message):
    if message.reply_to_message:
        name = message.text.replace("/set ", "")
        user = message.reply_to_message.from_user
        users[name.lower()] = user.username
        bot.reply_to(message, f"ثبت شد: {name}")

@bot.message_handler(func=lambda message: True)
def tag_user(message):
    text = message.text.lower()
    if text in users:
        bot.reply_to(message, f"@{users[text]}")

bot.infinity_polling()
