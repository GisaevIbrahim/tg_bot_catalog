from aiogram import Router, F
from aiogram.types import CallbackQuery

from database.db_select_all_dresses import select_all_dresses
from dir_show.menu_dress_show.keyboards_show_submenu import keyboard_show_submenu_func
from dir_start.keyboard_start import keyboard_start_func

router = Router()

OLD_SIZE_NAME = {
    'size_sml': 'Первый размер (S, M, L)',
    'size_xl': 'Второй размер (XL)',
    'size_xxl': 'Третий размер (XXL)',
}


@router.callback_query(F.data == 'show_all')
async def show_dress_func(callback: CallbackQuery):
    await callback.answer()
    dresses = select_all_dresses()

    if not dresses:
        await callback.message.answer('Нет доступных платьев.')
        return

    for dress in dresses:
        photo_id, description, size, dress_id = dress

        new_size_name = OLD_SIZE_NAME.get(size, size)

        result = f'''
{description}\n
{new_size_name}
Номер: {dress_id}
'''
        await callback.message.delete()
        await callback.message.answer_photo(photo=photo_id, caption=result.strip())

    # await callback.message.answer('Выберите следующее действие:', reply_markup=keyboard_start_func())
    await callback.message.answer('Выберите действие:', reply_markup=keyboard_show_submenu_func())

# После вывода всх платьев, появятся кнопки вариантов показа платьев. Раньше появлялись стартовые кнопки.
