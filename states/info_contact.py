from telebot.handler_backends import State, StatesGroup


class InfoState(StatesGroup):
    name_surname = State()
    position = State()
    city = State()
    clinic = State()
    phone_number = State()
