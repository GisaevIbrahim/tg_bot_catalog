from aiogram import Router, F
from aiogram.types import CallbackQuery, InputMediaPhoto
from aiogram.fsm.context import FSMContext

from database.db_select_dresses_by_sizes import select_dresses_by_sizes
from dir_show.dir_show_by_size.keyboard_show_by_size import keyboard_show_by_size_func
from dir_states.state_for_show_bi_size import DressSizeState


router = Router()

OLD_SIZE_NAME = {
    'size_sml': 'Первый размер (S, M, L)',
    'size_xl': 'Второй размер (XL)',
    'size_xxl': 'Третий размер (XXL)',
}

@router.callback_query(F.data == 'show_by_size')
async def show_by_size_func(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await callback.message.edit_reply_markup(reply_markup=None)
    await callback.message.answer('Выберите размер', reply_markup=keyboard_show_by_size_func())
    await state.set_state(DressSizeState.show_size_dress)

@router.callback_query(DressSizeState.show_size_dress)
async def process_by_size(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    size_code = callback.data
    dresses = select_dresses_by_sizes(size_code)
    if not dresses:
        await callback.message.answer(f'Платья с такими размерами не найдены. Попробуйте другой размер', reply_markup=keyboard_show_by_size_func())
        return

    for dress in dresses:
        photo_id, description, size, dress_id = dress

        new_size_name = OLD_SIZE_NAME.get(size, size)

        result = f'''
    {description}\n
    {new_size_name}
    Номер: {dress_id}
    '''
        # await callback.message.delete()
        await callback.message.answer_photo(photo=photo_id, caption=result.strip())

    # await callback.message.answer('Выберите следующее действие:', reply_markup=keyboard_start_func())
    await callback.message.answer('Выберите следующее действие:', reply_markup=keyboard_show_by_size_func())




    # if not dresses:
    #     await callback.message.answer(f'Платья с такими размерами не найдены. Попробуйте другой размер', reply_markup=keyboard_show_by_size_func())
    #
    # for dress in dresses:
    #     photo_id, description, size, dress_id = dress
    #     caption = f'ID: {dress_id}\nРазмер: {size}\nОписание: {description}'
    #     await callback.message.answer_photo(photo_id, caption=caption)
    #
    # await state.clear()
