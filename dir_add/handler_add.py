from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message
from database.db_insert_dress import insert_dress

from dir_add.keyboard_add_size import keyboard_add_size_func
from dir_start.keyboard_start import keyboard_start_func
from dir_states.state_for_add import UserForm

router = Router()


@router.callback_query(F.data == "add_dress") # Перехват кэллбека "добавить платье" из keyboard_start.py из keyboard_start_func()
async def cmd_add_dress(callback: CallbackQuery, state: FSMContext): # Срабатывает cmd_add_dress(). Создаем объекты-запросы callback и state.
    # await callback.message.edit_reply_markup(reply_markup=None) # После нажатии кнопки "добавить платье" кнопки start_menu_func() исчезают.
    # await callback.message.edit_text(' ', reply_markup=None)
    await callback.message.delete() # удаляем старое сообщение с кнопками
    await callback.message.answer('Добавьте фото') # новое сообщение 'Добавьте фото'
    await state.set_state(UserForm.add_photo_id)


@router.message(UserForm.add_photo_id)
async def photo_state_func(message: Message, state: FSMContext):
    if not message.photo:
        await message.answer('Вы забыли добавить фото')
        return
    photo = message.photo[-1].file_id
    await state.update_data(photo=photo) # сохраняем photo в временное хранилище FSM (словарь).
    await message.answer('Добавьте описание')
    await state.set_state(UserForm.add_description)


@router.message(UserForm.add_description)
async def description_state_func(message: Message, state: FSMContext):
    if not message.text:
        await message.answer('Вы забыли добавить описание')
        return
    description = message.text.strip()
    await state.update_data(description=description) # сохраняем description в временное хранилище FSM (словарь).
    await message.answer('Укажите размер платья', reply_markup=keyboard_add_size_func())
    await state.set_state(UserForm.add_size) # ?


@router.callback_query(UserForm.add_size)
async def size_state_func(callback: CallbackQuery, state: FSMContext): # callback - Здесь хранится нажатый кэлбек в предыдущем хенжлере
    size = callback.data # Почему не message.callback ?
    await callback.message.edit_reply_markup(reply_markup=None) # После нажатии кнопки с выбором размера, кнопки size_buttons_func() исчезают.
    await state.update_data(size=size) # сохраняем size в временное хранилище FSM (словарь).
    data = await state.get_data()
    photo = data['photo']
    description = data['description']

    try:
        insert_dress(photo_id=photo, description=description, size=size)
        await callback.message.answer('Платье добавлено', reply_markup=keyboard_start_func())
    except Exception as e:
        await callback.message.answer(f'Произошла ошибка при добавлении платья: {str(e)}')

    await state.clear()
