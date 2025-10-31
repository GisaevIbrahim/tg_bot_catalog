from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def keyboard_main_menu_show_func():
    buttons = [
        [InlineKeyboardButton(text='Все в наличии', callback_data='show_all')],
        [InlineKeyboardButton(text='По номеру', callback_data='show_by_id')],
        [InlineKeyboardButton(text='По размеру', callback_data='show_by_size')],
        [InlineKeyboardButton(text='Назад', callback_data='back_to_start_menu')]
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)
