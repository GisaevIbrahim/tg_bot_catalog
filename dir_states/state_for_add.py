from aiogram.fsm.state import State, StatesGroup


class UserForm(StatesGroup):
    add_photo_id = State()
    add_description = State()
    add_size = State()
