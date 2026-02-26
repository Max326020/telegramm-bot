import telebot
import config
from password_generator import pass_gen
import os
import random

# Замени 'TOKEN' на токен твоего бота
# Этот токен ты получаешь от BotFather, чтобы бот мог работать
bot = telebot.TeleBot(config.TOKEN)

it_memes = os.listdir("./img/it-memes")
wolf_memes = os.listdir("./img/wolf-memes")
materials_decay = {
    "пластик" : "от 100 до 1000 лет",
    "сигареты" : "от 5 до 15 лет",
    "аллюминий" : "от 80 до 500 лет",
    "стекло" : "до 1000000 лет",
    "полиэтилен" : "от 100 до 500 лет",
}

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я твой Telegram бот. Напиши что-нибудь!")

@bot.message_handler(commands=['hello'])
def send_hello(message):
    bot.reply_to(message, "Привет! Как дела?")

@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")


@bot.message_handler(commands=["pass"])
def send_pass(message):
    words = message.text.split()
    if len(words) > 1:
        return bot.send_message(message.chat.id, f"Ваш пароль: {pass_gen(words[1])}")
    password = pass_gen(8)
    bot.send_message(message.chat.id, f"Ваш пароль: {password}")


@bot.message_handler(commands=["calc"])
def send_calc(message):
    words = message.text.split()
    if len(words) > 3:
        num1 = int(words[1])
        num2 = int(words[3])
        operator = words[2]
        if operator == "+":
            return bot.send_message(message.chat.id, f"{num1 + num2}")
        elif operator == "-":
            return bot.send_message(message.chat.id, f"{num1 - num2}")
        elif operator == "*":
            return bot.send_message(message.chat.id, f"{num1 * num2}")
        elif operator == ":" or operator == "/":
            if num2 != 0:
                return bot.send_message(message.chat.id, f"{num1 / num2}")
            else:
                return bot.send_message(message.chat.id, "На ноль делить нельзя.")
        return bot.send_message(message.chat.id, "Такого действия не существует.")
    return bot.send_message(message.chat.id, "Пример написан неправильно.")
            
@bot.message_handler(commands=["it_memes"])
def send_it_memes(message):
    words = message.text.split()
    if len(words) > 1:
        number = int(words[1])
        if number > 0 and number < len(it_memes):
            with open(f"./img/it-memes/{it_memes[number - 1]}", "rb") as f:
                return bot.send_photo(message.chat.id, f)
    with open(f"./img/it-memes/{random.choice(it_memes)}", "rb") as f:
        return bot.send_photo(message.chat.id, f)

@bot.message_handler(commands=["wolf_memes"])
def send_wolf_memes(message):
    words = message.text.split()
    if len(words) > 1:
        number = int(words[1])
        if number > 0 and number < len(wolf_memes):
            with open(f"./img/wolf-memes/{wolf_memes[number - 1]}", "rb") as f:
                return bot.send_photo(message.chat.id, f)
    with open(f"./img/wolf-memes/{random.choice(wolf_memes)}", "rb") as f:
        return bot.send_photo(message.chat.id, f)

@bot.message_handler(commands=['heh'])
def send_heh(message):
    count_heh = int(message.text.split()[1]) if len(message.text.split()) > 1 else 5
    bot.reply_to(message, "he" * count_heh)

@bot.message_handler(commands=["poll"])
def create_poll(message):
    bot.send_message(message.chat.id, "Тест на знание артиклей по английскому")
    answer_options = ["a", "an", "the", "-"]

    bot.send_poll(
        chat_id=message.chat.id,
        question="We are going to '' park.",
        options=answer_options,
        type="quiz",
        correct_option_id=2,
        is_anonymous=False,
    )

@bot.message_handler(commands=["decay"])
def send_decay(message):
    words = message.text.split()
    if len(words) > 1:
        materials = words[1:]
        for i in materials:
            m = i.lower()
            if m in materials_decay:
                bot.send_message(message.chat.id, f"{m} разлагается {materials_decay[m]}")
            else:
                bot.send_message(message.chat.id, "Материал не найден.")
    else:
        bot.send_message(message.chat.id, "Напишите после команды название материала.")
    

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)

bot.polling()