import telebot
from telebot import types
import time
from requests.exceptions import ReadTimeout, ConnectionError
from Config import TOKEN
from BB import get_data

bot=telebot.TeleBot(TOKEN)

password='Test'

user_states = {}

@bot.message_handler(commands=['start'])
def handle_start(message):
    bot.send_message(message.chat.id, "Привет")

@bot.message_handler(func=lambda message: message.text == 'Test')
def handle_request(message):
    bot.delete_message(message.chat.id, message.message_id)
    user_states[message.chat.id] = 'Ожидание пароля'
    bot.send_message(message.chat.id, "Введите пароль")
    print(user_states)

@bot.message_handler(func=lambda message: user_states.get(message.chat.id) == 'Ожидание пароля')
def handle_password(message):
    if message.text == password:
        bot.delete_message(message.chat.id, message.message_id)
        user_states[message.chat.id] = 'Отчет получен'
        markup = types.InlineKeyboardMarkup()
        btn1 = types.InlineKeyboardButton(text='Об-1',callback_data='Об-1')
        btn2 = types.InlineKeyboardButton(text='Об-2',callback_data='Об-2')
        btn3 = types.InlineKeyboardButton(text='Об-3',callback_data='Об-3')
        btn4 = types.InlineKeyboardButton(text='Об-4',callback_data='Об-4')
        btn5 = types.InlineKeyboardButton(text='Об-6',callback_data='Об-6')
        btn6 = types.InlineKeyboardButton(text='Об-7',callback_data='Об-7')
        btn7 = types.InlineKeyboardButton(text='Об-8',callback_data='Об-8')
        btn8 = types.InlineKeyboardButton(text='Об-13',callback_data='Об-13')
        btn9 = types.InlineKeyboardButton(text='Об-15',callback_data='Об-15')
        btn10 = types.InlineKeyboardButton(text='Об-16',callback_data='Об-16')
        btn11 = types.InlineKeyboardButton(text='Об-17',callback_data='Об-17')
        btn12 = types.InlineKeyboardButton(text='Об-18',callback_data='Об-18')
        btn13 = types.InlineKeyboardButton(text='Об-19',callback_data='Об-19')
        btn14 = types.InlineKeyboardButton(text='Об-20',callback_data='Об-20')
        btn15 = types.InlineKeyboardButton(text='Об-21',callback_data='Об-21')
        btn16 = types.InlineKeyboardButton(text='Об-23',callback_data='Об-23')
        btn17 = types.InlineKeyboardButton(text='Об-25',callback_data='Об-25')
        btn18 = types.InlineKeyboardButton(text='Об-26',callback_data='Об-26')
        btn19 = types.InlineKeyboardButton(text='Об-27',callback_data='Об-27')
        btn20 = types.InlineKeyboardButton(text='Об-28',callback_data='Об-28')
        btn21 = types.InlineKeyboardButton(text='Об-29',callback_data='Об-29')
        btn22 = types.InlineKeyboardButton(text='Об-292',callback_data='Об-292')
        btn23 = types.InlineKeyboardButton(text='Об-30',callback_data='Об-30')
        btn24 = types.InlineKeyboardButton(text='Об-32',callback_data='Об-32')
        btn25 = types.InlineKeyboardButton(text='Об-33',callback_data='Об-33')
        btn26 = types.InlineKeyboardButton(text='Об-35',callback_data='Об-35')
        btn27 = types.InlineKeyboardButton(text='Об-36',callback_data='Об-36')
        btn28 = types.InlineKeyboardButton(text='Об-38',callback_data='Об-38')
        btn29 = types.InlineKeyboardButton(text='Об-42',callback_data='Об-42')
        btn30 = types.InlineKeyboardButton(text='Об-44',callback_data='Об-44')
        btn31 = types.InlineKeyboardButton(text='Об-46',callback_data='Об-46')
        btn32 = types.InlineKeyboardButton(text='Об-47',callback_data='Об-47')
        btn33 = types.InlineKeyboardButton(text='Об-48',callback_data='Об-48')
        btn34 = types.InlineKeyboardButton(text='Об-49',callback_data='Об-49')
        btn35 = types.InlineKeyboardButton(text='Об-50',callback_data='Об-50')
        btn36 = types.InlineKeyboardButton(text='Об-54',callback_data='Об-54')
        btn37 = types.InlineKeyboardButton(text='Об-56',callback_data='Об-56')
        btn38 = types.InlineKeyboardButton(text='Об-58',callback_data='Об-58')
        btn39 = types.InlineKeyboardButton(text='Об-61',callback_data='Об-61')
        btn40 = types.InlineKeyboardButton(text='Об-63',callback_data='Об-63')
        btn41 = types.InlineKeyboardButton(text='Об-64',callback_data='Об-64')
        btn42 = types.InlineKeyboardButton(text='Об-73',callback_data='Об-73')
        btn43 = types.InlineKeyboardButton(text='Об-74',callback_data='Об-74')
        btn44 = types.InlineKeyboardButton(text='Об-75',callback_data='Об-75')
        btn45 = types.InlineKeyboardButton(text='Об-76',callback_data='Об-76')
        btn46 = types.InlineKeyboardButton(text='Об-77',callback_data='Об-77')
        btn47 = types.InlineKeyboardButton(text='Об-78',callback_data='Об-78')
        btn48 = types.InlineKeyboardButton(text='Об-79',callback_data='Об-79')
        btn49 = types.InlineKeyboardButton(text='Об-80',callback_data='Об-80')
        markup.add(btn1,btn2,btn3,btn4,btn5,btn6,btn7,btn8,btn9,btn10,btn11,btn12,btn13,btn14,btn15,btn16,btn17,btn18,btn19,btn20,btn21,btn22,btn23,btn24, btn25,btn26,btn27,btn28,btn29,btn30,btn31,btn32,btn33,btn34,btn35,btn36,btn37,btn38,btn39,btn40,btn41,btn42,btn43,btn44,btn45,btn46,btn47,btn48,btn49)
        bot.send_message(message.chat.id, "Выберите объект:", reply_markup=markup)
        print(user_states)
    else:
        bot.send_message(message.chat.id, "Неверный пароль")
        user_states.pop(message.chat.id, None)
        print(user_states)


@bot.callback_query_handler(func=lambda call: True)
def call_back_querry(call):
    if call.data == 'Об-1':
        request=(get_data(name='Об - 1'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-2':
        request=(get_data(name='Об - 2'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-3':
        request=(get_data(name='Об - 3'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-4':
        request=(get_data(name='Об - 4'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-6':
        request=(get_data(name='Об - 6'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-7':
        request=(get_data(name='Об - 7'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-8':
        request=(get_data(name='Об - 8'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-13':
        request=(get_data(name='Об - 13'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-15':
        request=(get_data(name='Об - 15'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-16':
        request=(get_data(name='Об - 16'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-17':
        request=(get_data(name='Об - 17'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-18':
        request=(get_data(name='Об - 18'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-19':
        request=(get_data(name='Об - 19'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-20':
        request=(get_data(name='Об - 20'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-21':
        request=(get_data(name='Об - 21'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-23':
        request=(get_data(name='Об - 23'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-25':
        request=(get_data(name='Об - 25'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-26':
        request=(get_data(name='Об - 26'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-27':
        request=(get_data(name='Об - 27'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-28':
        request=(get_data(name='Об - 28'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-29':
        request=(get_data(name='Об - 29'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-292':
        request=(get_data(name='Об - 292'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-30':
        request=(get_data(name='Об - 30'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-32':
        request=(get_data(name='Об - 32'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-33':
        request=(get_data(name='Об - 33'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-35':
        request=(get_data(name='Об - 35'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-36':
        request=(get_data(name='Об - 36'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-38':
        request=(get_data(name='Об - 38'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-42':
        request=(get_data(name='Об - 42'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-44':
        request=(get_data(name='Об - 44'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-46':
        request=(get_data(name='Об - 46'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-47':
        request=(get_data(name='Об - 47'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-48':
        request=(get_data(name='Об - 48'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-49':
        request=(get_data(name='Об - 49'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-50':
        request=(get_data(name='Об - 50'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-54':
        request=(get_data(name='Об - 54'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-56':
        request=(get_data(name='Об - 56'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-58':
        request=(get_data(name='Об - 58'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-61':
        request=(get_data(name='Об - 61'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-63':
        request=(get_data(name='Об - 63'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-64':
        request=(get_data(name='Об - 64'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-73':
        request=(get_data(name='Об-73'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-74':
        request=(get_data(name='Об - 74'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-75':
        request=(get_data(name='Об 75'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-76':
        request=(get_data(name='Об - 76'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-77':
        request=(get_data(name='Об - 77'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-78':
        request=(get_data(name='Об - 78'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-79':
        request=(get_data(name='Об - 79'))
        bot.send_message(call.message.chat.id,request)
    if call.data == 'Об-80':
        request=(get_data(name='об-80'))
        bot.send_message(call.message.chat.id,request)






while True:
    try:
        bot.polling(none_stop=True, interval=0, timeout=60, long_polling_timeout=60)
    except ReadTimeout:
        print("[WARNING] Read timeout. Retrying in 15 seconds...")
        time.sleep(15)
    except ConnectionError:
        print("[WARNING] Connection error. Retrying in 15 seconds...")
        time.sleep(15)
    except Exception as e:
        print(f"[ERROR] Unexpected exception: {e}")
        time.sleep(15)