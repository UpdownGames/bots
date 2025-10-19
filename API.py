import requests
import wikipedia
from telebot import TeleBot, types 
token = '8378693765:AAHsZZTfGvfL9lhrWKdXpIo3I8yOBuYQLQY'
bot = TeleBot(token)
wikipedia.set_lang("ru")
def random_duck():
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']

@bot.message_handler(commands=['duck'])
def duck(message):
    url = random_duck()
    bot.send_message(message.chat.id, url)
@bot.message_handler(commands=['wiki'])
def wii(message):
    text = ' '.join(message.text.split(' ')[1:])
    results = wikipedia.search(text)
    markup = types.InlineKeyboardMarkup()
    for res in results:
        markup.add(types.InlineKeyboardButton(res, callback_data=res))
        bot.send_message(message.chat.id, text='Смотри что нашел!', reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data)
def answer(call):
    page = wikipedia.page(call.data)
    bot.send_message(call.message.chat.id, text = page.title)
    bot.send_message(call.message.chat.id, text = page.summary)
    bot.send_message(call.message.chat.id, text = page.url)

if __name__ =='__main__':
    bot.polling(none_stop=True)