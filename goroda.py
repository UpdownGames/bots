from telebot import TeleBot,types
import json
from random import choice
token = '8390369242:AAFI1c8_vLIzAqBakfJ-ksNS73mOl3M-pTg'
bot = TeleBot(token)
game = False
data = []
used_words = []
leaderboard = {}
with open('cities.txt', 'r', encoding= 'utf-8') as f:
    cities = [word.strip().lower() for word in f.readlines()]

def select_letter(text):
    i = 1
    while text[-1+1] in ('ь','й','ъ','ы'):
        i +=1
    return text[-1+i]

@bot.message_handler(commands=['goroda'])
def start_game(message):
    global game
    global letter 
    game = True
    city = choice(cities)
    letter = select_letter(city)
    bot.send_message(message.chat.id, text = city)

@bot.message_handler()
def play(message):
    global game
    global used_words, letter, points
    if game == True:
        if message.text.lower() in used_words:
            bot.send_message(message.chat.id, 'город назывался')
            return
        if message.text.lower() != letter:
            bot.send_message(message.chat.id, 'не та буква')
            return
        if message.text.lower() in cities:
            letter = select_letter(message.text.lower())
            used_words.append(message.text.lower())
        if message.text.lower() in data:
            if message.from_user.first_name in leaderboard:
                leaderboard[message.from_user.first_name] += 1
            else:
                leaderboard[message.from_user.first_name] = 1
        for city in cities:
            if city[0] == letter and city not in used_words:
                letter = select_letter(city)
                bot.send_message(message.chat.id, city)
                used_words.append(city)
                return
        
        bot.send_message(message.chat.id, 'я проиграл')
        game = False
        return
    bot.send_message(message.chat.id,'Города на такую букву нет')

@bot.message_handler(commands= ['save'])
def save(message):
    with open('leaderboard.json', 'w',encoding='utf-8') as f:
        json.dump(leaderboard,f)
    bot.send_message(message.chat.id, 'сохранено')


if __name__ =='__main__':
    bot.polling(none_stop=True)