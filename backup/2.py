from aiogram import Router, F
from aiogram.types import CallbackQuery, InputMediaPhoto
from aiogram.fsm.context import FSMContext

from database.db_select_dress_by_sizes import select_dresses_by_sizes
from dir_show.dir_show_by_size.keyboard_two import keyboard_two_func
from dir_states.state_for_show_bi_size import DressSizeState


router = Router()

OLD_SIZE_NAME = {
    'size_sml': 'Первый размер (S, M, L)',
    'size_xl': 'Второй размер (XL)',
    'size_xxl': 'Третий размер (XXL)',
}

SIZE_MAP = {
    'size_sml': 'S, M, L',
    'size_xl': 'XL',
    'size_xxl': 'XXL',
}


@router.callback_query(F.data == 'show_by_size')
async def show_by_size_func(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await callback.message.edit_reply_markup(reply_markup=None)
    await callback.message.answer('Выберите размер платьев:', reply_markup=keyboard_two_func())
    await state.set_state(DressSizeState.show_size_dress)


@router.callback_query(DressSizeState.show_size_dress)
async def process_by_size(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    size_code = callback.data  # например: 'size_xl'
    size_name = SIZE_MAP.get(size_code)

    if not size_name:
        await callback.message.answer('Неизвестный размер.')
        return

    dresses = select_dresses_by_sizes(size_name)

    if not dresses:
        await callback.message.answer(f'Платья размера {size_name} не найдены.')
        await state.clear()
        return

    # Показываем все платья
    for dress in dresses:
        photo_id, description, size, dress_id = dress
        caption = f'ID: {dress_id}\nРазмер: {size}\nОписание: {description}'
        await callback.message.answer_photo(photo_id, caption=caption)

    await state.clear()
