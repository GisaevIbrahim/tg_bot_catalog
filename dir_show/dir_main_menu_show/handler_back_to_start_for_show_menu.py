from aiogram import Router, F
from aiogram.types import CallbackQuery

from dir_start.keyboard_start import keyboard_start_func

router = Router()


@router.callback_query(F.data == 'back_to_start_menu')
async def back_to_start_menu_func(callback: CallbackQuery):
    await callback.message.edit_reply_markup(reply_markup=keyboard_start_func())