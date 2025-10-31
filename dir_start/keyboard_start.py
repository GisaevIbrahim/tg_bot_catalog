from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def keyboard_start_func():
    buttons = [
        [InlineKeyboardButton(text='Добавить платье', callback_data='add_dress')],
        [InlineKeyboardButton(text='Смотреть платье', callback_data='show_dresses')]
    ]
    keyboard = InlineKeyboardMarkup(inline_keyboard=buttons)
    return keyboard
