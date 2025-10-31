from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext

from database.db_select_dress_by_id import select_dress_by_id
from dir_show.dir_show_by_size.keyboard_show_by_size import keyboard_show_by_size_func
from dir_show.dir_show_by_size.keyboard_two import keyboard_two_func
from dir_states.state_for_show_bi_size import DressSizeState


router = Router()

OLD_SIZE_NAME = {
    'size_sml': 'Первый размер (S, M, L)',
    'size_xl': 'Второй размер (XL)',
    'size_xxl': 'Третий размер (XXL)',
}


@router.callback_query(F.data == 'show_by_size')
async def show_by_size_func(callback: CallbackQuery, state: FSMContext, message: Message):
    await callback.answer()
    await callback.message.edit_reply_markup(reply_markup=None)
    # await callback.message.delete()
    await message.answer('Выберите размер платьев:', reply_markup=keyboard_two_func())
    await state.set_state(DressSizeState.show_size_dress)


@router.message(DressSizeState.show_size_dress)
async def process_by_size(message: Message, state: FSMContext):
    data_size = pass




    try:
        dress_id = int(message.text)
    except ValueError:
        await message.answer('Введите корректный номер')
        return

    dress = select_dress_by_id(dress_id)

    if not dress:
        await message.answer('Платье с таким номером не найдено.')
        return

    photo_id, description, size, id = dress

    new_size_name = OLD_SIZE_NAME.get(size, size)

    result = f'{description}\n{new_size_name}\nНомер: {id}'

    await message.answer_photo(photo=photo_id, caption=result)

    await state.clear()

    await message.answer('Выберите следующее действие:', reply_markup=keyboard_show_by_size_func())
