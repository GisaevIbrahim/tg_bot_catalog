from aiogram import Router, F
from aiogram.types import CallbackQuery

from dir_show.dir_main_menu_show.keyboards_main_menu_show import keyboard_main_menu_show_func

router = Router()


@router.callback_query(F.data == 'show_dresses')
async def handler_main_menu_show_func(callback: CallbackQuery):
    await callback.message.edit_reply_markup(reply_markup=keyboard_main_menu_show_func())
