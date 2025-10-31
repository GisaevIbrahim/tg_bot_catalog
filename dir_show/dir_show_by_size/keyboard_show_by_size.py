from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def keyboard_show_by_size_func():
    buttons = [
        [InlineKeyboardButton(text='Первый размер (S, M, L)', callback_data='size_sml')],
        [InlineKeyboardButton(text='Второй размер (XL)', callback_data='size_xl')],
        [InlineKeyboardButton(text='Третий размер (XXL)', callback_data='size_xxl')],
        [InlineKeyboardButton(text='Назад', callback_data='back_for_show_by_size')]
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)
