from keybords.reply.contact import reguest_contact
from loader import bot
from states.info_contact import InfoState
from telebot.types import Message

import re

@bot.message_handler(commands=["survey"])
def survey(message: Message)-> None:
    bot.set_state(message.from_user.id, InfoState.name_surname,message.chat.id)
    bot.send_message(message.from_user.id, f'Привет {message.from_user.username} введите свое имя и фамилию')


@bot.message_handler(state=InfoState.name_surname)
def get_name_surname(message: Message)-> None:
    if message.text.isalpha():
        if re.match(r'^[a-zA-Z]+\Z', message.text) is not None:
            bot.send_message(message.from_user.id, 'Теперь введите должность')
            bot.set_state(message.from_user.id, InfoState.position, message.chat.id)

            with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
                data['name_surname'] = message.text

    else:
        bot.send_message(message.from_user.id, 'Имя и фамилия должны содержать английские буквы')


@bot.message_handler(state=InfoState.position)
def get_position(message: Message) -> None:
    bot.send_message(message.from_user.id, 'Теперь введите город')
    bot.set_state(message.from_user.id, InfoState.city, message.chat.id)

    with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
        data['position'] = message.text


@bot.message_handler(state=InfoState.city)
def get_city(message: Message) -> None:
    bot.send_message(message.from_user.id, 'Теперь введите клинику')
    bot.set_state(message.from_user.id, InfoState.clinic, message.chat.id)

    with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
        data['city'] = message.text


@bot.message_handler(state=InfoState.clinic)
def get_clinic(message: Message) -> None:
    bot.send_message(message.from_user.id,
                     'Теперь отправь свой номер нажав на кнопку',
                     reply_markup=reguest_contact())
    bot.set_state(message.from_user.id, InfoState.phone_number, message.chat.id)

    with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
        data['clinic'] = message.text


@bot.message_handler(content_types=['text', 'contact'],state=InfoState.phone_number)
def get_contact(message: Message) -> None:
    if message.content_type == 'contact':
        with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
            data['phone_number'] = message.contact.phone_number

            text = f'Спасибо за предоставленную информацию ваши данные: \n' \
                   f'Имя - {data['name_surname']}\n Должность - {data['position']} \n' \
                   f'Город - {data['city']}\n Клиника - {data['clinic']}\n Номер телефона - {data['phone_number']}'
            bot.send_message(message.from_user.id,text)
    else:
        bot.send_message(message.from_user.id, 'Чтобы отправить контактную информацию нажми на кнопку')
