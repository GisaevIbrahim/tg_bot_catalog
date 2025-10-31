from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from dir_start.keyboard_start import keyboard_start_func

router = Router()


@router.message(CommandStart())
async def start_cmd_func(message: Message):
    await message.answer('Выберите действие', reply_markup=keyboard_start_func())

