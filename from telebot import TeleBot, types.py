from telebot import TeleBot, types
import json
token = '8403015392:AAGDOwaFLN0eqLBlRfNZSPZ57i61Gj0M-Sw'
bot = TeleBot(token)
game = False
index = 0
points = 0


with open('victorina.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

def get_n_quest(data, index):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    for i in range(4):
        btn = types.KeyboardButton(data[index]['вариант'][i])
        markup.add(btn)
    markup.add(types.KeyboardButton('Выход'))
    return markup
@bot.message_handler(commands=['points'])
def ppoints(message):
    bot.send_message(message.chat.id, f'вот твои очки {points}')
@bot.message_handler(commands=['quizz'])
def start_quizz(message):
    global index
    game= True
    markup=get_n_quest(data,index)
    bot.send_message(message.chat.id, text=data[index]['вопрос'],reply_markup=markup)

@bot.message_handler()
def victorinas(message):
    global game
    global index
    global points 
    if game:
        if message.text == data[index]['ответ']:
            bot.send_message(message.chat.id, 'правильно')
            points +=1
    
        elif message.text == 'Выход':
            game = False
            bot.send_message(message.chat.id, 'Пока')
            return
        else:
            bot.send_message(message.chat.id, f'неправильно! правильный ответ - {data[index]['ответ']}')
            
        index +=1
        markup = get_n_quest(data, index)
        bot.send_message(message.chat.id, text=data[index]['вопрос'], reply_markup=markup)  

if __name__ =='__main__':
    bot.polling(none_stop=True)