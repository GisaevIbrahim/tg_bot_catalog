from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def keyboard_add_size_func():
    buttons = [
        [InlineKeyboardButton(text='Первый размер (S, M, L)', callback_data='size_sml')],
        [InlineKeyboardButton(text='Второй размер (XL)', callback_data='size_xl')],
        [InlineKeyboardButton(text='Третий размер (XXL)', callback_data='size_xxl')]
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)
