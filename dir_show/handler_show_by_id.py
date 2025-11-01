from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext
from database.db_select_dress_by_id import select_dress_by_id

from dir_show.dir_main_menu_show.keyboards_main_menu_show import keyboard_main_menu_show_func
from dir_states.state_for_show_by_id import DressIdState


router = Router()

OLD_SIZE_NAME = {
    'size_sml': 'Первый размер (S, M, L)',
    'size_xl': 'Второй размер (XL)',
    'size_xxl': 'Третий размер (XXL)',
}


@router.callback_query(F.data == 'show_by_id')
async def fsm_dress_show_by_id_func(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    # await callback.message.edit_reply_markup(reply_markup=None)
    await callback.message.delete()
    await callback.message.answer('Введите номер платья:')
    await state.set_state(DressIdState.show_id_dress)
    await callback.message.delete()


@router.message(DressIdState.show_id_dress)
async def process_by_id(message: Message, state: FSMContext):

    try:
        dress_id = int(message.text)
    except ValueError:
        await message.answer('Введите корректный номер')
        return

    dress = select_dress_by_id(dress_id)

    if not dress:
        await message.answer('Платье с таким номером не найдено.')
        await message.answer('Выберите действие:', reply_markup=keyboard_main_menu_show_func())
        return

    photo_id, description, size, id = dress

    new_size_name = OLD_SIZE_NAME.get(size, size)

    result = f'{description}\n{new_size_name}\nНомер: {id}'

    await message.answer_photo(photo=photo_id, caption=result)

    await state.clear()

    await message.answer('Выберите действие:', reply_markup=keyboard_main_menu_show_func())
